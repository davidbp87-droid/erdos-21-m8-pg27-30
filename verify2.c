/* Independent second implementation: brute force over ALL 7-subsets of the
   57 points of PG(2,7); none may meet every witness line. Also checks
   8-uniformity and pairwise intersection (exactly 1 point, as lines).
   Witness lines are embedded below (point indices as in witness.json). */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
static const int W[30][8] = {
{1,8,15,22,29,36,43,50},{0,8,9,10,11,12,13,14},{4,8,18,28,31,41,44,54},
{6,8,20,25,30,42,47,52},{5,8,19,23,34,38,49,53},{1,14,21,28,35,42,49,56},
{1,11,18,25,32,39,46,53},{1,13,20,27,34,41,48,55},{1,12,19,26,33,40,47,54},
{1,9,16,23,30,37,44,51},{6,13,18,23,35,40,45,50},{6,14,19,24,29,41,46,51},
{7,11,17,23,29,42,48,54},{5,10,21,25,29,40,44,55},{2,12,20,28,29,37,45,53},
{3,9,18,27,29,38,47,56},{0,22,23,24,25,26,27,28},{3,11,20,22,31,40,49,51},
{7,10,16,22,35,41,47,53},{4,9,19,22,32,42,45,55},{0,43,44,45,46,47,48,49},
{4,14,17,27,30,40,43,53},{0,36,37,38,39,40,41,42},{2,11,19,27,35,36,44,52},
{7,12,18,24,30,36,49,55},{2,14,15,23,31,39,47,55},{5,11,15,26,30,41,45,56},
{6,10,15,27,32,37,49,54},{3,13,15,24,33,42,44,53},{4,12,15,25,35,38,48,51}};
int main(void){
    uint64_t line[30];
    for(int i=0;i<30;i++){ line[i]=0; for(int j=0;j<8;j++) line[i]|=1ULL<<W[i][j]; }
    for(int i=0;i<30;i++) for(int j=i+1;j<30;j++){
        int c=__builtin_popcountll(line[i]&line[j]);
        if(c!=1){ printf("FAIL intersection %d %d = %d\n",i,j,c); return 1; }
    }
    printf("pairwise intersections all exactly 1: PASS\n");
    /* point -> mask of lines through it (30 bits) */
    uint32_t pl[57]={0};
    for(int i=0;i<30;i++) for(int j=0;j<8;j++) pl[W[i][j]]|=1u<<i;
    const uint32_t ALL=(30==32)?0xFFFFFFFFu:((1u<<30)-1);
    long long total=0; int found=0;
    int c[7];
    for(c[0]=0;c[0]<57&&!found;c[0]++)
    for(c[1]=c[0]+1;c[1]<57&&!found;c[1]++)
    for(c[2]=c[1]+1;c[2]<57&&!found;c[2]++)
    for(c[3]=c[2]+1;c[3]<57&&!found;c[3]++)
    for(c[4]=c[3]+1;c[4]<57&&!found;c[4]++)
    for(c[5]=c[4]+1;c[5]<57&&!found;c[5]++)
    for(c[6]=c[5]+1;c[6]<57;c[6]++){
        total++;
        uint32_t u=pl[c[0]]|pl[c[1]]|pl[c[2]]|pl[c[3]]|pl[c[4]]|pl[c[5]]|pl[c[6]];
        if(u==ALL){ printf("FAIL 7-cover %d %d %d %d %d %d %d\n",c[0],c[1],c[2],c[3],c[4],c[5],c[6]); found=1; break; }
    }
    printf("7-subsets checked: %lld (C(57,7)=264385836 expected if complete)\n",total);
    if(found) return 1;
    /* negative control: first 10 lines DO have a 7-cover (brute force small) */
    uint32_t ALL10=(1u<<10)-1; int f2=0;
    for(c[0]=0;c[0]<57&&!f2;c[0]++)for(c[1]=c[0]+1;c[1]<57&&!f2;c[1]++)
    for(c[2]=c[1]+1;c[2]<57&&!f2;c[2]++)for(c[3]=c[2]+1;c[3]<57&&!f2;c[3]++)
    for(c[4]=c[3]+1;c[4]<57&&!f2;c[4]++)for(c[5]=c[4]+1;c[5]<57&&!f2;c[5]++)
    for(c[6]=c[5]+1;c[6]<57;c[6]++){
        uint32_t u=0; for(int k=0;k<7;k++) u|=pl[c[k]];
        if( (u&ALL10)==ALL10 ){ f2=1; break; }
    }
    printf("control (10-line subfamily has 7-cover): %s\n", f2?"PASS":"FAIL");
    if(!f2) return 1;
    printf("PASS no 7-cover; tau=8 (any single line is an 8-cover)\n");
    return 0;
}
