typedef unsigned long U; typedef unsigned int W;
#define P(b,o) (*(U*)((b)+(o)))
#define I(b,o) (*(W*)((b)+(o)))
#define EQ(a,b) ((((U)(a)^(U)(b))&0xffffffffffffffUL)==0)
typedef struct { U ptr; U ticks; U lastinv; U lastitem; W reports; W pad; } Actor;
typedef struct { U magic; U events; Actor actors[8]; } State;
static U clean(U p){return p&0xffffffffffffffUL;}
static int sane(U p){p=clean(p);return p>65536 && p<0x1000000000000UL && !(p&7);}
static int isa(U b,U obj){
 U cl=P(obj,16),want=P(b,0x7368168);
 if(!sane(cl)||!want)return 0;
 for(int i=0;i<48 && sane(cl);i++){if(EQ(cl,want))return 1;cl=P(cl,0x30);}
 return 0;
}
static U table(U b){return P(b,0x74f21e8);}
static W count(U b){return I(b,0x74f21f4);}
static U item_for(U b,U obj){
 U t=table(b);W n=count(b);if(!t||n>3000000||!obj)return 0;
 for(W i=0;i<n;i++){U it=t+(U)i*24;if(EQ(P(it,0),obj))return it;}
 return 0;
}
static int inv_valid(U b,U obj,U it){
 if(!it|| (I(it,8)&0x3c000000U)||!sane(obj))return 0;
 return P(obj,0)!=0 && isa(b,obj);
}
static char* word(char*p,const char*s){while(*s)*p++=*s++;return p;}
static char* hex(char*p,U v){*p++='0';*p++='x';for(int i=60;i>=0;i-=4){int d=(v>>i)&15;*p++=d<10?'0'+d:'a'+d-10;}return p;}
static void logline(U b,const char*event,U a,U inv,U aux,U it){
 char msg[384],*p=msg;p=word(p,event);p=word(p," actor=");p=hex(p,a);p=word(p," inv=");p=hex(p,inv);p=word(p," aux=");p=hex(p,aux);
 if(it&&inv){p=word(p," objflags=");p=hex(p,I(it,8));p=word(p," vt=");p=hex(p,P(inv,0));p=word(p," class=");p=hex(p,P(inv,16));p=word(p," outer=");p=hex(p,P(inv,32));
  if(isa(b,inv)){p=word(p," owner=");p=hex(p,P(inv,0x1a8));p=word(p," world=");p=hex(p,P(inv,0x1e0));}
 }
 *p=0;((int(*)(int,const char*,const char*))(b+0x2704260))(4,"ARK_RELOAD",msg);
}
__attribute__((visibility("default"))) void trace_dispatch(U b,U event,U *args,U ctx){
 State*s=(State*)(b+0x7675000);if(s->magic!=0x41524b5452434532UL){s->magic=0x41524b5452434532UL;logline(b,"probe-start-v2",0,0,0,0);}
 U obj=args[0],it=0;
 if(event==1){ // called before the player's inventory tick, x19 is the character
  U a=ctx,inv=P(a,0x1070);if(!inv)return;
  Actor *r=0;for(int i=0;i<8;i++)if(EQ(s->actors[i].ptr,a)||!s->actors[i].ptr){r=&s->actors[i];r->ptr=a;break;}
  if(r)r->ticks++;
  U cached=(r && r->lastitem && r->lastitem<=count(b))?table(b)+(r->lastitem-1)*24:0;
  it=(r && EQ(r->lastinv,inv) && cached && EQ(P(cached,0),inv))?cached:item_for(b,inv);
  if(r){r->lastinv=inv;r->lastitem=it?(it-table(b))/24+1:0;}
  if(inv_valid(b,inv,it)){
   if(r && (r->ticks==1||r->ticks==30||r->ticks==120))logline(b,"tick-valid",a,inv,r->ticks,it);
   return;
  }
  U candidate=0;W matches=0,n=count(b);U t=table(b);
  if(t&&n<=3000000)for(W i=0;i<n;i++){
   U qi=t+(U)i*24,q=P(qi,0);if(!q||EQ(q,inv)||(I(qi,8)&0x3c000000U))continue;
   if(!inv_valid(b,q,qi))continue;
   if(EQ(P(q,0x1a8),a)||EQ(P(q,32),a)){candidate=q;matches++;}
  }
  if(!r || r->reports++<4)logline(b,"tick-invalid",a,inv,matches,it);
  if(matches==1){P(a,0x1070)=candidate;logline(b,"reconnected-owned-inventory",a,candidate,inv,item_for(b,candidate));}
  return;
 }
 if(event==2){ // setter, before the original write
  if(s->events++<512)logline(b,"set-inventory",obj,args[1],P(obj,0x1070),item_for(b,args[1]));return;
 }
 if(event==3){if(s->events++<512)logline(b,"inventory-constructor",0,obj,0,0);return;}
 if(event==4||event==5){if(s->events++<512)logline(b,event==4?"inventory-load-entry":"inventory-destroy",0,obj,args[1],item_for(b,obj));return;}
 if(event==8){it=item_for(b,obj);if(!inv_valid(b,obj,it))logline(b,"active-tick-invalid",0,obj,0,it);}
}
