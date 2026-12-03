from hall_helpers import *
import json,hashlib,shutil,numpy as np
S=Path(__file__).parent
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def matrix(a):
 a=np.array(a);m=tg.CreateMatrix();m.SetCoordinateSystem(tg.CreatePoint(*a[:3,3]),*[tg.CreateVector(*a[:3,i]) for i in range(3)]);return m
def array(m):return np.array([[m.Cell(i,j) for j in range(1,5)] for i in range(1,5)])
def bounds(b):return np.array([[getattr(p,k)*10 for k in ['X','Y','Z']] for p in [b.PreciseRangeBox.MinPoint,b.PreciseRangeBox.MaxPoint]])
def plane(cd,y,name):
 p=cd.WorkPlanes.AddFixed(tg.CreatePoint(0,y/10,0),tg.CreateUnitVector(1,0,0),tg.CreateUnitVector(0,0,1));p.Name=name;p.Visible=False;return p
def params(cd,values):
 for name,expression in values.items():
  try:p=cd.Parameters.UserParameters.Item(name);p.Expression=expression
  except Exception:cd.Parameters.UserParameters.AddByExpression(name,expression,C.kMillimeterLengthUnits)
def sketch(cd,p,name):
 s=cd.Sketches.Add(p);s.Name=name;return s
def fixed(s,entities):
 for e in entities:s.GeometricConstraints.AddGround(e)
 s.Solve();s.Visible=False
def rounded(s,cx,cz,w,h,r):
 pts=[(cx-w/2+r,cz-h/2),(cx+w/2-r,cz-h/2),(cx+w/2,cz-h/2+r),(cx+w/2,cz+h/2-r),(cx+w/2-r,cz+h/2),(cx-w/2+r,cz+h/2),(cx-w/2,cz+h/2-r),(cx-w/2,cz-h/2+r)];es=[]
 point=lambda p:tg.CreatePoint2d(p[0]/10,p[1]/10)
 vs=[s.SketchPoints.Add(point(p),False) for p in pts]
 for i in [0,2,4,6]:es.append(s.SketchLines.AddByTwoPoints(vs[i],vs[(i+1)%8]))
 centers=[(cx+w/2-r,cz-h/2+r),(cx+w/2-r,cz+h/2-r),(cx-w/2+r,cz+h/2-r),(cx-w/2+r,cz-h/2+r)]
 for i,c in zip([1,3,5,7],centers):es.append(s.SketchArcs.AddByCenterStartEndPoint(point(c),vs[i],vs[(i+1)%8],True))
 fixed(s,es);return es
def rectangle(s,cx,cz,w,h):
 es=list(s.SketchLines.AddAsTwoPointRectangle(tg.CreatePoint2d((cx-w/2)/10,(cz-h/2)/10),tg.CreatePoint2d((cx+w/2)/10,(cz+h/2)/10)));fixed(s,es);return es
def circles(s,centers,diameter,cd):
 es=[]
 for x,z in centers:
  c=s.SketchCircles.AddByCenterRadius(tg.CreatePoint2d(x/10,z/10),cd.Parameters.Item(diameter).Value/2);s.GeometricConstraints.AddGround(c.CenterSketchPoint);s.DimensionConstraints.AddDiameter(c,tg.CreatePoint2d(x/10+.2,z/10+.2)).Parameter.Expression=diameter;es.append(c)
 s.Solve();s.Visible=False;return es
def extrude(cd,s,name,depth,positive=True,cut=False,taper=None):
 de=cd.Features.ExtrudeFeatures.CreateExtrudeDefinition(s.Profiles.AddForSolid(),C.kCutOperation if cut else C.kJoinOperation);de.SetDistanceExtent(depth,C.kPositiveExtentDirection if positive else C.kNegativeExtentDirection)
 if taper is not None:de.TaperAngle=taper
 f=cd.Features.ExtrudeFeatures.Add(de);f.Name=name;s.Visible=False;return f
def contour(s,loop,transform=None):
 es=[];vertices={}
 def point(p):
  p=p.Copy()
  if transform is not None:p.TransformBy(transform)
  return s.ModelToSketchSpace(p)
 def vertex(p):
  key=(round(p.X,8),round(p.Y,8))
  if key not in vertices:vertices[key]=s.SketchPoints.Add(p,False)
  return vertices[key]
 for e in loop.Edges:
  start=point(e.StartVertex.Point);end=point(e.StopVertex.Point);g=e.Geometry
  if e.GeometryType==C.kLineSegmentCurve:es.append(s.SketchLines.AddByTwoPoints(vertex(start),vertex(end)))
  elif e.GeometryType==C.kCircularArcCurve:
   center=point(g.Center);cross=(start.X-center.X)*(end.Y-center.Y)-(start.Y-center.Y)*(end.X-center.X);es.append(s.SketchArcs.AddByCenterStartEndPoint(center,vertex(start),vertex(end),cross>0))
  elif e.GeometryType==C.kCircleCurve:es.append(s.SketchCircles.AddByCenterRadius(point(g.Center),g.Radius))
  else:raise AssertionError(('Unsupported native contour',int(e.GeometryType)))
 return es
def outerloop(face):return next(x for x in face.EdgeLoops if x.IsOuterEdgeLoop)
def loopbox(loop):
 pts=[v.Point for e in loop.Edges for v in [e.StartVertex,e.StopVertex]];a=np.array([[p.X*10,p.Y*10,p.Z*10] for p in pts]);return np.array([a.min(0),a.max(0)])
def pocket_profile(cd,p,face,transform,name,clearance=.15):
 s=sketch(cd,p,name);es=contour(s,outerloop(face),transform);oldx=max(e.RangeBox.MaxPoint.X for e in es)
 s.Solve()
 offset=list(s.OffsetSketchEntitiesUsingDistance(col(es),clearance/10,True,False,False))
 if max(e.RangeBox.MaxPoint.X for e in offset)<oldx:
  for e in offset:e.Delete()
  offset=list(s.OffsetSketchEntitiesUsingDistance(col(es),clearance/10,False,False,False))
 for e in es:e.Construction=True
 for e in offset:e.Construction=False
 fixed(s,es+offset);assert max(e.RangeBox.MaxPoint.X for e in offset)>oldx;return s
def copy_native(source,new):
 target=O/new;assert not target.exists();doc(source).SaveAs(str(target),True);return doc(target)
def base_solid(d,body,name):
 de=d.ComponentDefinition.Features.NonParametricBaseFeatures.CreateDefinition();de.BRepEntities=col([body]);de.OutputType=C.kSolidOutputType;de.IsAssociative=False;f=d.ComponentDefinition.Features.NonParametricBaseFeatures.AddByDefinition(de);f.Name=name;return f
def save_only(d):health(d);d.Save2(False);assert Path(d.FullFileName).is_file()
def body_difference(a,b):
 x=app.TransientBRep.Copy(a);app.TransientBRep.DoBoolean(x,app.TransientBRep.Copy(b),C.kBooleanTypeDifference);return x.Volume(.0001)*1000 if x.Faces.Count else 0
