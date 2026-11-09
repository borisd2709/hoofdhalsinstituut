// @ts-nocheck
async function getProfile() {
  const res = await fetch(
    "http://127.0.0.1:8000/api/dashboard/",
    {
      cache: "no-store",
    }
  );

  return res.json();
}

export default async function ProfilePage() {
  const data = await getProfile();

  return (
    <div>
      <h1>Mijn profiel</h1>

      <p>Kaakbelasting: {data.jawScore}%</p>

      <p>Nekbelasting: {data.neckScore}%</p>

      <p>Stress: {data.stressScore}%</p>
    </div>
  );
}
