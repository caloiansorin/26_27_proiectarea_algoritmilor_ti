#include <iostream>
using namespace std;
void flip (int v[], int max)
{
    int c, start=0;
    while (start<max)
    {
        c=v[start];
        v[start]=v[max];
        v[max]=c;
        max--;
        start++;
    }
}
void flipsort(int v[], int n)
{
    int idmax;
    while (n>1)
    {
        idmax=0;
        for (int i=1;i<n;i++)
        {
            if (v[i]>v[idmax])
                idmax=i;
        }
        if (idmax!=(n-1))
            {
            if (idmax!=0)
                flip(v, idmax);
            flip(v, n-1);
            }
        n--;
    }
}
int main()
{
    int v[50], n;
    cout << "Introd nr. elemente\n";
    cin >> n;
    cout << "Introd elementele\n";
    for (int i=0;i<n;i++)
        cin >> v[i];
    flipsort(v, n);
    cout << "Vectorul sortat:\n";
    for (int i=0; i<n;i++)
        cout << v[i] << " ";
}
