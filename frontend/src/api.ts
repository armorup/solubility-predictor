export async function predictSolubility(smiles: string) {
  const response = await fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ smiles })
  });

  if (!response.ok) {
    throw new Error("API error");
  }

  return await response.json();
}