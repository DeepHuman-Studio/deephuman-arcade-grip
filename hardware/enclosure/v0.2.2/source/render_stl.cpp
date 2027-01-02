// CPU STL rasterizer; produces orthographic engineering image of exact meshes.
// Usage: render_stl manifest.txt output.ppm centroid.tsv width height vx vy vz
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
struct V{double x,y,z; V operator+(V a)const{return{x+a.x,y+a.y,z+a.z};} V operator-(V a)const{return{x-a.x,y-a.y,z-a.z};} V operator*(double k)const{return{x*k,y*k,z*k};}};
double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};} V norm(V a){return a*(1/sqrt(max(1.e-20,dot(a,a))));}
struct Tri{V n,a,b,c;};
struct Part {string id,path;int r,g,b;V offset;vector<Tri> mesh;V center;};
#pragma pack(push,1)
struct BinaryTri {float n[3],v[9];uint16_t attr;};
#pragma pack(pop)
int main(int argc,char**argv){
 if(argc!=9){cerr<<"args";return 1;}
 ifstream in(argv[1]); vector<Part> parts; string line;
 V camera=norm({stod(argv[6]),stod(argv[7]),stod(argv[8])}),right=norm(cross({0,0,1},camera)),up=norm(cross(camera,right));
 double lx=1e9,ly=1e9,hx=-1e9,hy=-1e9;
 while(getline(in,line)){if(line.empty())continue;istringstream ss(line);Part p;ss>>p.id>>p.path>>p.r>>p.g>>p.b>>p.offset.x>>p.offset.y>>p.offset.z;ifstream s(p.path,ios::binary);if(!s){cerr<<p.path;return 2;}char head[80];uint32_t count;s.read(head,80);s.read((char*)&count,4);p.mesh.reserve(count);V lo={1e9,1e9,1e9},hi={-1e9,-1e9,-1e9};
 for(uint32_t i=0;i<count;i++){BinaryTri t;s.read((char*)&t,sizeof t);V a={t.v[0],t.v[1],t.v[2]},b={t.v[3],t.v[4],t.v[5]},c={t.v[6],t.v[7],t.v[8]};
 a=a+p.offset;b=b+p.offset;c=c+p.offset;
 for(V v:{a,b,c}){lx=min(lx,dot(v,right));hx=max(hx,dot(v,right));ly=min(ly,dot(v,up));hy=max(hy,dot(v,up));lo={min(lo.x,v.x),min(lo.y,v.y),min(lo.z,v.z)};hi={max(hi.x,v.x),max(hi.y,v.y),max(hi.z,v.z)};}
 p.mesh.push_back({{t.n[0],t.n[1],t.n[2]},a,b,c});
 } p.center=(lo+hi)*.5;parts.push_back(move(p));
 }
 int w=stoi(argv[4]),h=stoi(argv[5]);double margin=0.075,scale=min(w*(1.-2*margin)/(hx-lx),h*(1.-2*margin)/(hy-ly)),cx=(lx+hx)*.5,cy=(ly+hy)*.5;
 auto pr=[&](V v)->V{return{w*.5+(dot(v,right)-cx)*scale,h*.5-(dot(v,up)-cy)*scale,dot(v,camera)};};
 vector<float> zbuf(w*h,-numeric_limits<float>::max());vector<unsigned char> img(w*h*3);vector<int> owner(w*h,-1);
 // Neutral gradient for a clear engineering drawing.
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){int i=y*w+x;double t=1.-(double)y/h;img[3*i]=238+int(9*t);img[3*i+1]=241+int(8*t);img[3*i+2]=242+int(8*t);}
 V l1=norm(camera*.35+up*.8-right*.65),l2=norm(camera*.25+right*.8+up*.35);
 for(int j=0;j<(int)parts.size();j++){auto &p=parts[j];for(auto &t:p.mesh){
 if(dot(t.n,camera)<-0.01)continue;
 V a=pr(t.a),b=pr(t.b),c=pr(t.c);
 double area=(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x);if(abs(area)<1e-8)continue;
 int x0=max(0,(int)floor(min({a.x,b.x,c.x}))),x1=min(w-1,(int)ceil(max({a.x,b.x,c.x}))),y0=max(0,(int)floor(min({a.y,b.y,c.y}))),y1=min(h-1,(int)ceil(max({a.y,b.y,c.y})));
 double shade=.62+.50*max(0.,dot(t.n,l1))+.16*max(0.,dot(t.n,l2));
 double rim=.06*pow(1.-max(0.,dot(t.n,camera)),2.);
 double spec=.12*pow(max(0.,dot(t.n,norm(l1+camera))),18.);
 auto col=[&](int k){return (unsigned char)clamp(k*shade + 255*(spec+rim),0.,255.);};unsigned char R=col(p.r),G=col(p.g),B=col(p.b);
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){double px=x+.5,py=y+.5;double q=((b.x-px)*(c.y-py)-(b.y-py)*(c.x-px))/area;double s=((c.x-px)*(a.y-py)-(c.y-py)*(a.x-px))/area;double u=1-q-s;if(q<-.00001||s<-.00001||u<-.00001)continue;double z=q*a.z+s*b.z+u*c.z;int i=y*w+x;if(z>zbuf[i]){zbuf[i]=z;owner[i]=j;img[3*i]=R;img[3*i+1]=G;img[3*i+2]=B;}}
 }}
 ofstream fs(argv[2],ios::binary);fs<<"P6\n"<<w<<" "<<h<<"\n255\n";fs.write((char*)img.data(),img.size());
 // Visible part centroids (use actual visible pixel center nearest geometric center)
 ofstream labels(argv[3]);for(int j=0;j<(int)parts.size();j++){V p=pr(parts[j].center);double best=1e30;int bx=(int)p.x,by=(int)p.y,count=0;for(int y=0;y<h;y++)for(int x=0;x<w;x++)if(owner[y*w+x]==j){count++;double d=(x-p.x)*(x-p.x)+(y-p.y)*(y-p.y);if(d<best){best=d;bx=x;by=y;}}labels<<parts[j].id<<"\t"<<bx<<"\t"<<by<<"\t"<<count<<"\n";}
 cerr<<"rendered "<<parts.size()<<" parts "<<w<<"x"<<h<<"\n";
}
