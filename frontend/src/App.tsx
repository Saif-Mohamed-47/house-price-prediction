import { useState } from 'react';
import { HomePage } from './pages/HomePage';
import { ResultPage } from './pages/ResultPage';
import type { PredictionResponse, PredictionRequest } from './types/prediction';

export function App() {
  const [result, setResult] = useState<PredictionResponse | null>(null);
  const [requestData, setRequestData] = useState<PredictionRequest | null>(null);

  const handleResult = (res: PredictionResponse, req: PredictionRequest) => {
    setResult(res);
    setRequestData(req);
  };

  const handleBack = () => {
    setResult(null);
    setRequestData(null);
  };

  return (
    <div>
      {result && requestData ? (
        <ResultPage result={result} request={requestData} onBack={handleBack} />
      ) : (
        <HomePage onResult={handleResult} />
      )}
    </div>
  );
}

export default App;
