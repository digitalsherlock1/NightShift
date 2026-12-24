#include <initializer_list>
#include <cassert>
#include <cstring>
#include <cstdio>
#include "engine.cpp"
int main(){
 for(int i=0;i<100;i++) for(int seed=0;seed<40;seed++){
    start(i,seed);
    assert(stage()==0&&score()==100&&pin(0,1)==-1);
    for(int r:{2,0,1}){
        int match=-1;
        for(int k=0;k<3;k++){
            if(!strcmp(inspect(r,k),clue(r))){assert(match==-1);match=k;}
        }
        assert(match>=0);
        if(seed%2){assert(pin(r,(match+1)%3)==0);assert(pin(r,(match+1)%3)==-1);}
        assert(pin(r,match)==1&&pinned(r));
    }
    for(int j=1;j<3;j++){
        assert(stage()==j);
        int good=strcmp(option(0),cases[i][3+2*j])?1:0;
        if(seed%2)assert(answer(1-good)==0);
        assert(answer(good)==1);
    }
    assert(stage()==3&&score()==(seed%2?50:100));
 }
 puts("4000 complete rounds passed");
}
