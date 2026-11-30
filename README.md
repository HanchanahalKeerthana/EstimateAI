# EstimateAI

**AI-Assisted Cost Estimation and Project Planning**

EstimateAI is a web application that combines structured cost calculations with AI-powered analysis to help users evaluate project requirements, estimate costs, assess feasibility, and plan resources.

## Features

- **Project Setup:** Define project details, scope, and requirements.
- **Cost Estimation:** Calculate estimated costs using project inputs and resource requirements.
- **Feasibility Analysis:** Evaluate project feasibility and identify constraints.
- **AI-Powered Suggestions:** Generate recommendations for project requirements, features, and technical decisions.
- **Risk Assessment:** Identify potential risks and planning challenges.
- **Resource Planning:** Organize the resources required for project execution.
- **Project Roadmap:** Structure development stages and milestones.
- **Scenario Comparison:** Compare alternative project plans and estimated costs.
- **Market Research:** Explore relevant market considerations.

## Machine Learning Implementation

EstimateAI includes a machine learning component that predicts project development effort based on project-related input features.

- A Gradient Boosting model is trained using software project estimation data.
- The trained model is saved and loaded using Joblib.
- A Python FastAPI backend exposes an API endpoint for effort prediction.
- The React frontend communicates with the backend through a dedicated ML API service.

### ML Prediction Screenshot

The following screenshot demonstrates the machine learning model's effort prediction running locally within EstimateAI.

<img width="1600" height="847" alt="WhatsApp Image 2026-11-30 at 10 08 00 PM" src="https://github.com/user-attachments/assets/b4eaedc3-3e34-4ee2-b7b8-91dafc01d2a6" />


### ML Model – Local Execution

The ML backend currently runs separately from the frontend.

**Terminal 1 – Frontend and Gemini API**

```bash
npx vercel dev --listen 5173
```

**Terminal 2 – ML Backend**

```bash
python ./ml/api.py
```

The ML backend runs at `http://127.0.0.1:8000`.

**Deployment Note:** The Python ML backend is currently configured for local execution and has not yet been deployed as a cloud service. Therefore, ML effort predictions are available when running the complete application locally but are not available through the deployed Vercel application.

The formula-based cost calculations and Gemini-powered explanations are separate features.

## Technology Stack

- React
- TypeScript
- Vite
- Google Gemini API
- Firebase Authentication
- CSS

## Getting Started

### Prerequisites

- Node.js
- npm
- A configured Firebase project
- A Google Gemini API key

### Installation

Clone the repository and install the dependencies:

```bash
git clone https://github.com/HanchanahalKeerthana/EstimateAI.git
cd EstimateAI
npm install
```

Start the development server:

```bash
npm run dev
```

Open the local URL provided in the terminal.

## Configuration

Configure Firebase Authentication with the sign-in providers required by the application. Add the Gemini API key through the application's Settings interface when prompted.

## Project Status

EstimateAI is a hackathon prototype focused on cost estimation, feasibility analysis, resource planning, and AI-assisted project decisions.

## Future Improvements

- Validate estimates against historical actual costs.
- Improve estimation accuracy using past project data.
- Introduce confidence intervals and accuracy metrics.
- Refine resource cost predictions and reporting.

## License

No license has been specified yet.
