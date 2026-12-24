// Card indexes are stable under translation. UI shuffles their display order.
extern "C" {
__attribute__((export_name("check"))) int check(int room,int first,int second,int third){
    if (room<0 || room>3) return 0;
    if (room==1) return first==0 && second==1 && third==2;
    return first==0;
}
__attribute__((export_name("points"))) int points(int errors,int hints){
    if(errors<0||errors>8||hints<0||hints>4)return 20;
    int value=100-errors*10-hints*5;
    return value<20?20:value;
}
}
