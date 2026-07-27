import React from 'react';
import { PredictionForm } from '../components/PredictionForm';
import type { PredictionResponse, PredictionRequest } from '../types/prediction';
import { Sparkles, ShieldCheck, TrendingUp, Cpu } from 'lucide-react';

interface HomePageProps {
  onResult: (result: PredictionResponse, request: PredictionRequest) => void;
}

export const HomePage: React.FC<HomePageProps> = ({ onResult }) => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-indigo-50/30 to-violet-50/40 text-slate-900 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto text-center mb-12">
        <div className="inline-flex items-center space-x-2 px-4 py-1.5 bg-indigo-100 text-indigo-700 rounded-full text-xs font-semibold uppercase tracking-wider mb-4 shadow-sm">
          <Sparkles className="w-3.5 h-3.5" />
          <span>AI-Powered Real Estate Valuation</span>
        </div>
        <h1 className="text-4xl sm:text-5xl font-extrabold text-slate-900 tracking-tight mb-4">
          Indian House Price Predictor
        </h1>
        <p className="text-lg text-slate-600 max-w-2xl mx-auto">
          Get accurate, data-driven property valuation estimates instantly using our advanced Random Forest machine learning pipeline trained on 187k+ listings.
        </p>

        {/* Feature badges */}
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 mt-8 max-w-2xl mx-auto">
          <div className="flex items-center space-x-3 bg-white p-3 rounded-xl shadow-sm border border-slate-100">
            <Cpu className="w-5 h-5 text-indigo-600 flex-shrink-0" />
            <span className="text-xs font-medium text-slate-700">Random Forest Regressor (R² ~0.92)</span>
          </div>
          <div className="flex items-center space-x-3 bg-white p-3 rounded-xl shadow-sm border border-slate-100">
            <ShieldCheck className="w-5 h-5 text-emerald-600 flex-shrink-0" />
            <span className="text-xs font-medium text-slate-700">Robust Outlier Filtered</span>
          </div>
          <div className="flex items-center space-x-3 bg-white p-3 rounded-xl shadow-sm border border-slate-100">
            <TrendingUp className="w-5 h-5 text-violet-600 flex-shrink-0" />
            <span className="text-xs font-medium text-slate-700">Top 50+ Locations Covered</span>
          </div>
        </div>
      </div>

      <PredictionForm onResult={onResult} />
    </div>
  );
};
