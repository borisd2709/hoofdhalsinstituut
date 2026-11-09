import { BodySystems } from "./components/BodySystems";


export default function Home() {
  return (
    <main className="bg-white text-gray-900">

      {/* HERO */}
      <section className="relative min-h-screen flex items-center">

        {/* Achtergrondbeeld */}
        <div
          className="absolute inset-0 bg-cover bg-center opacity-30"
          style={{
            backgroundImage:
              "url('/images/hero-calm.jpg')", // rustige foto (geen behandeling!)
          }}
        />
        

        <div className="relative max-w-4xl mx-auto px-6 py-32">
          <h1 className="text-4xl md:text-6xl font-semibold leading-tight mb-6">
            Je hoeft niet alles nog beter te begrijpen.
            <br />
            Soms ligt de volgende stap in het ervaren wat je lichaam al weet.
          </h1>

          <p className="text-lg text-gray-700 mb-10 max-w-2xl">
            Wanneer spanning zich vastzet in je kaak, nek, ademhaling of gehoor,
            is meer uitleg niet altijd de oplossing.
            Soms begint verandering bij aandacht, beweging en het opnieuw leren voelen.
          </p>

          <div className="flex gap-4">
            <a href="/afspraak" className="bg-black text-white px-6 py-3">
              Maak een afspraak
            </a>
            <a href="/werkwijze" className="border px-6 py-3">
              Ontdek mijn werkwijze
            </a>
          </div>
        </div>
      </section>

      {/* HERKENNING (GEEN BEELD!) */}
      <section className="py-24 bg-gray-50">
        <div className="max-w-3xl mx-auto px-6">
          <h2 className="text-3xl font-semibold mb-8">
            Misschien herken je dit
          </h2>

          <ul className="space-y-4 text-gray-700 text-lg">
            <li>Je kaken staan vaak gespannen zonder dat je het wil</li>
            <li>Je blijft nadenken over wat er aan de hand is</li>
            <li>Je lichaam voelt onrustig, zelfs als je “snapt” wat er speelt</li>
            <li>Je hebt al van alles geprobeerd, maar niets landt echt</li>
            <li>Je aandacht gaat steeds terug naar je klacht</li>
          </ul>

          <p className="mt-8 text-lg">
            En ergens voel je: <em>ik snap het wel… maar het verandert niet echt</em>
          </p>
        </div>
      </section>

      {/* VISIE */}
      <section className="py-24">
        <div className="max-w-3xl mx-auto px-6">
          <h2 className="text-3xl font-semibold mb-8">
            Niet alleen begrijpen — maar ervaren
          </h2>

          <p className="text-gray-700 mb-6 leading-relaxed">
            Veel klachten zijn geen fout in het lichaam, maar een patroon dat is vastgelopen.
          </p>

          <p className="text-gray-700 mb-6 leading-relaxed">
            Het lichaam probeert zich voortdurend aan te passen.
            Soms blijft dat systeem “aan” staan.
          </p>

          <p className="text-gray-700 leading-relaxed">
            Verandering ontstaat vaak pas wanneer je lichaam weer gaat ervaren
            dat het ook anders kan.
          </p>
        </div>
      </section>

      {/* INGANGEN */}
      <section className="py-24 bg-gray-50">
        <div className="max-w-5xl mx-auto px-6">
          <h2 className="text-3xl font-semibold mb-12">
            Waar merk je het?
          </h2>

          <div className="grid md:grid-cols-3 gap-6 text-lg">
            
            <a href="/kaakspanning" className="p-6 border hover:bg-white">
              Kaakspanning
            </a>
            <a href="/tinnitus" className="p-6 border hover:bg-white">
              Tinnitus / oorsuizen
            </a>
            <a href="/hoofdpijn" className="p-6 border hover:bg-white">
              Hoofdpijn
            </a>
            <a href="/nek-schouderspanning" className="p-6 border hover:bg-white">
              Nek/schouderspanning
            </a>
            <a href="/bekken-rugspanning" className="p-6 border hover:bg-white">
              bekken/rugspanning
            </a>
            
          </div>
        </div>
      </section>

      {/* WERKWIJZE + SUBTIEL BEELD */}
      <section className="py-24">
        <div className="grid md:grid-cols-4 gap-8 mt-12">

          <div>
            <h3 className="font-semibold mb-2">Verkennen</h3>
            <p className="text-sm text-gray-600">kijken naar het geheel</p>
          </div>

          <div>
            <h3 className="font-semibold mb-2">Ervaren</h3>
            <p className="text-sm text-gray-600">voelen wat er gebeurt</p>
          </div>

          <div>
            <h3 className="font-semibold mb-2">Bewegen</h3>
            <p className="text-sm text-gray-600">nieuwe patronen</p>
          </div>

          <div>
            <h3 className="font-semibold mb-2">Integreren</h3>
            <p className="text-sm text-gray-600">in je dagelijks leven</p>
          </div>

        </div>

        <a href="/werkwijze" className="inline-block mt-8 border px-6 py-3">
          Bekijk mijn werkwijze
        </a>

        {/* Beeld */}
        <div
          className="h-[400px] bg-cover bg-center rounded"
          style={{
            backgroundImage: "url('/images/body awareness.jpg')",
          }}
        />
      </section>
      <BodySystems />

      

      {/* OVER BORIS */}
      <section className="py-24 bg-gray-50">
        <div className="max-w-5xl mx-auto px-6 grid md:grid-cols-2 gap-12 items-center">

          <div
            className="h-[400px] bg-cover bg-center rounded"
            style={{
              backgroundImage: "url('/images/boris.jpg')",
            }}
          />

          <div>
            <h2 className="text-3xl font-semibold mb-6">
              Over Boris
            </h2>

            <p className="text-gray-700 mb-6">
              Met meer dan 25 jaar ervaring werk ik met mensen die vaak al een lange zoektocht achter zich hebben.
            </p>

            <p className="text-gray-700">
              Mijn manier van werken richt zich niet alleen op de klacht,
              maar op het herstellen van vertrouwen in het lichaam zelf.
            </p>

            <a href="/over-boris" className="inline-block mt-8 border px-6 py-3">
              Lees meer
            </a>
          </div>
        </div>
      </section>

      {/* CTA MET NATUUR */}
      <section className="relative py-24 text-center text-white">

        <div
          className="absolute inset-0 bg-cover bg-center opacity-40"
          style={{
            backgroundImage: "url('/images/nature.jpg')",
          }}
        />

        <div className="relative">
          <h2 className="text-3xl mb-6">
            Wil je dit niet alleen begrijpen, maar ook ervaren?
          </h2>

          <a href="/afspraak" className="bg-black text-white px-6 py-3">
            Maak een afspraak
          </a>
        </div>
      </section>

    </main>
  )
}
