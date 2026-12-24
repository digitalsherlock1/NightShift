// Night Shift. Pure game state, shared by native and WebAssembly clients.
// No operating system, networking or forensic collection APIs.
#include "data.h"
static int id, seed, pins, mistakes, phase, viewed[3], failed[3];
static unsigned mix(unsigned n){
    n ^= n>>16; n *= 0x7feb352du; n ^= n>>15;
    n *= 0x846ca68bu; return n^(n>>16);
}
static int slot(int r){return mix(seed*31u+id*107u+r)% (r<3?3:2);}
extern "C" {
void start(int n,int s){
    id=(n>=0 && n<100)?n:0;
    seed=s; pins=mistakes=phase=0;
    for(int i=0;i<3;i++) viewed[i]=failed[i]=0;
}
const char* title(int n){return n>=0&&n<100?cases[n][0]:"";}
const char* group(int n){return n>=0&&n<10?chapter[n][0]:"";}
const char* room(int r){return r>=0&&r<3?chapter[id/10][r+1]:"";}
const char* tip(){return tips[id/10];}
const char* brief(){return cases[id][1];}
int stage(){return phase;} // 0 investigate, 1 conclude, 2 respond, 3 closed
int pinned(int r){return r>=0&&r<3 && (pins&(1<<r));}
int score(){return mistakes>=8?20:100-mistakes*10;}
int seen(int r,int k){
    return r>=0&&r<3&&k>=0&&k<3 && (viewed[r]&(1<<k));
}
int rejected(int r,int k){
    return r>=0&&r<3&&k>=0&&k<3 && (failed[r]&(1<<k));
}
// Unrelated records are drawn from the same chapter's other tickets.
const char* inspect(int r,int k){
    if(r<0||r>2||k<0||k>2)return "";
    viewed[r]|=1<<k;
    int delta=(k-slot(r)+3)%3;
    int shift=delta?1+(mix(seed*73u+id*7u+r)%9+4*(delta-1))%9:0;
    return cases[id/10*10+(id+shift)%10][2+r];
}
const char* clue(int r){return r>=0&&r<3?cases[id][2+r]:"";}
const char* note(int r){return pinned(r)?cases[id][2+r]:"";}
int pin(int r,int k){
    if(phase||!seen(r,k)||pinned(r)||rejected(r,k))return -1;
    if(k!=slot(r)){failed[r]|=1<<k; mistakes++;return 0;}
    pins|=1<<r;
    if(pins==7)phase=1;
    return 1;
}
const char* option(int k){
    if(phase<1||phase>2||k<0||k>1)return "";
    return cases[id][3+2*phase+(k!=slot(phase+2))];
}
int answer(int k){
    if(phase<1||phase>2||k<0||k>1)return -1;
    if(k!=slot(phase+2)){mistakes++;return 0;}
    phase++;return 1;
}
const char* finding(){return phase>=2?cases[id][5]:"";}
const char* response(){return phase==3?cases[id][7]:"";}
}
