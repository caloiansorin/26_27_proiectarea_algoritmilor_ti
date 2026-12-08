#include <iostream>
using namespace std;

struct Nod
{
    int valoare;
    Nod *stanga;
    Nod *dreapta;

    Nod(int x) : valoare(x), stanga(nullptr), dreapta(nullptr) {}
};

Nod *insereaza(Nod *radacina, int x)
{
    if (radacina == nullptr)
        return new Nod(x);

    if (x < radacina->valoare)
        radacina->stanga = insereaza(radacina->stanga, x);
    else
        radacina->dreapta = insereaza(radacina->dreapta, x);

    return radacina;
}

void parcurgereInordine(Nod *radacina)
{
    if (radacina == nullptr)
        return;

    parcurgereInordine(radacina->stanga);
    cout << radacina->valoare << ' ';
    parcurgereInordine(radacina->dreapta);
}

void elibereazaMemoria(Nod *radacina)
{
    if (radacina == nullptr)
        return;

    elibereazaMemoria(radacina->stanga);
    elibereazaMemoria(radacina->dreapta);
    delete radacina;
}

int main()
{
    int valori[] = {12, 5, 7, 3, 10, 1, 8};
    int n = sizeof(valori) / sizeof(valori[0]);

    Nod *radacina = nullptr;

    for (int i = 0; i < n; i++)
        radacina = insereaza(radacina, valori[i]);

    parcurgereInordine(radacina);
    cout << '\n';

    elibereazaMemoria(radacina);
    return 0;
}