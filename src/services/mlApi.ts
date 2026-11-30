
const ML_API_URL = 'http://127.0.0.1:8000';

export interface MLPredictionInput {
  estimated_effort: number;
  team_size: number;
  object_points: number;
  development_type: string;
  application_domain: string;
  programming_language: string;
}

export interface MLPrediction {
  predicted_effort: number;
  unit: string;
  model: string;
}

export async function predictEffort(
  input: MLPredictionInput
): Promise<MLPrediction> {
  const response = await fetch(`${ML_API_URL}/predict`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(input),
  });

  if (!response.ok) {
    throw new Error(`ML prediction failed (${response.status})`);
  }

  return response.json();
}
