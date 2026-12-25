# Narwal Freo S ir Home Assistant

Tai BELA-smart-home paruoštas neoficialus skydelio šablonas, o ne nauja „Narwal“ integracija. Gyvi duomenys gaunami iš [Narwal Robot Vacuum](https://github.com/pafeeu/narwal-integration), o papildomi priežiūros duomenys – iš [Narwal – Cloud](https://github.com/jverret1989/Narwal-Cloud).

## Diegimas

1. Per HACS („Custom repositories“ → „Integration“) įdiekite „Narwal Robot Vacuum“; laikykitės originalaus autoriaus instrukcijos.
2. Pridėkite integraciją HA nustatymuose ir pasirinkite tikrą savo Narwal paskyros regioną. Patikrinkite, ar rodomi roboto būsena ir baterija.
3. Jeigu reikia eksploatacinių dalių ir debesijos valymų istorijos, pridėkite „Narwal – Cloud“. Antrąją integraciją naudokite tik priežiūrai; nereikia įjungti eksperimentinio robotuko valdymo. Neįdiekite kitos integracijos, kuri taip pat naudoja domeną `narwal`.
4. Rinkitės [pilną šabloną](dashboard/full.template.json) arba [tik gyvų duomenų šabloną](dashboard/live-only.template.json). Reikalinga Home Assistant 2026.5 arba naujesnė versija.
5. Atsisiųskite projektą, nukopijuokite `entities.example.json` į `entities.local.json`. Savo HA objektų ID suraskite „Nustatymai → Įrenginiai ir paslaugos → Objektai“ ir įrašykite į kopiją prie atitinkamų šablono raktų.
6. Komandų eilutėje, projekto kataloge, paleiskite:

```bash
python3 tools/render_dashboard.py --variant full --list-entities
python3 tools/render_dashboard.py --variant full
```

Vietoje `full` galite naudoti `live-only`. Windows sistemoje, jei reikia, vietoje `python3` rašykite `py -3`.

7. HA sukurkite **naują tuščią skydelį**, jo redagavimo režime atidarykite „Raw configuration editor“ ir įklijuokite `dashboard.generated.json` turinį. Išsaugokite. Nepakeiskite jau naudojamo skydelio.

Šablonas yra angliškas, kad tiktų platesnei HA bendruomenei; HA objektų būsenų vertimai priklauso nuo jūsų sistemos. Visi prisijungimo duomenys ir konkretaus namo objektų ID pašalinti. Savo `entities.local.json` ir sugeneruoto skydelio viešai nekelkite.

## Kas patikrinta

Viename Freo S įrenginyje sėkmingai gauta baterijos būsena, roboto būsena, stotelės ir klaidų duomenys. Valymo progresas, plotas, trukmė, režimai ir kiti objektai aptikti, bet aktyvaus valymo reikšmės šiame projekte dar neišbandytos. Sukonfigūruoti paleidimo, pauzės, tęsimo, stabdymo ir grąžinimo į stotelę mygtukai; fizinio judėjimo testą dar reikia atlikti prižiūrint robotą. Freo S gyvo žemėlapio vaizdas nepalaikomas, o kambarių segmentus reikia susieti su savo HA patalpomis. Grafikai rodomi, tačiau šis skydelis jų nekeičia.

Daugiau: [angliška instrukcija](README.md) ir [patikros aprašymas](docs/validation.md).
