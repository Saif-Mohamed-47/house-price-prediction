import React from 'react';
import type { PredictionResponse, PredictionRequest } from '../types/prediction';
import { ArrowLeft, CheckCircle2, MapPin, Building, Layers, Bath, Home, IndianRupee } from 'lucide-react';

interface ResultPageProps {
  result: PredictionResponse;
  request: PredictionRequest;
  onBack: () => void;
}

export const ResultPage: React.FC<ResultPageProps> = ({ result, request, onBack }) => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-indigo-50/30 to-violet-50/40 text-slate-900 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-2xl mx-auto">
        <button
          onClick={onBack}
          className="inline-flex items-center space-x-2 text-indigo-600 font-semibold mb-8 hover:text-indigo-800 transition-colors"
        >
          <ArrowLeft className="w-5 h-5" />
          <span>Predict Another Property</span>
        </button>

        <div className="bg-white shadow-2xl rounded-3xl p-8 border border-slate-100 text-center relative overflow-hidden">
          <div className="absolute top-0 left-0 right-0 h-2 bg-gradient-to-r from-indigo-500 to-violet-500"></div>
          
          <div className="w-16 h-16 bg-emerald-50 text-emerald-600 rounded-2xl flex items-center justify-center mx-auto mb-4 shadow-inner">
            <CheckCircle2 className="w-8 h-8" />
          </div>

          <span className="text-sm font-semibold uppercase tracking-wider text-slate-400">Estimated Market Valuation</span>
          <div className="text-4xl sm:text-5xl font-black text-slate-900 my-3 flex items-center justify-center">
            <span className="text-indigo-600 mr-1">₹</span>
            <span>{result.formatted_price.replace('₹', '').trim()}</span>
          </div>
          <p className="text-xs text-slate-400 mb-8">Exact Amount: ₹ {result.predicted_price.toLocaleString('en-IN')}</p>

          <div className="bg-slate-50 rounded-2xl p-6 text-left border border-slate-100 mb-8">
            <h3 className="text-sm font-bold text-slate-800 uppercase tracking-wider mb-4">Property Summary</h3>
            <div className="grid grid-cols-2 gap-4 text-sm">
              <div className="flex items-center space-x-3 text-slate-600">
                <MapPin className="w-4 h-4 text-indigo-500" />
                <span>Location: <strong className="text-slate-800 uppercase">{request.location}</strong></span>
              </div>
              <div className="flex items-center space-x-3 text-slate-600">
                <Building className="w-4 h-4 text-indigo-500" />
                <span>Carpet Area: <strong className="text-slate-800">{request.carpet_area_sqft} sqft</strong></span>
              </div>
              <div className="flex items-center space-x-3 text-slate-600">
                <Layers className="w-4 h-4 text-indigo-500" />
                <span>Floor: <strong className="text-slate-800">{request.floor_num}</strong></span>
              </div>
              <div className="flex items-center space-x-3 text-slate-600">
                <Bath className="w-4 h-4 text-indigo-500" />
                <span>Bathrooms: <strong className="text-slate-800">{request.bathroom}</strong></span>
              </div>
              <div className="flex items-center space-x-3 text-slate-600">
                <Home className="w-4 h-4 text-indigo-500" />
                <span>Furnishing: <strong className="text-slate-800">{request.furnishing}</strong></span>
              </div>
              <div className="flex items-center space-x-3 text-slate-600">
                <IndianRupee className="w-4 h-4 text-indigo-500" />
                <span>Transaction: <strong className="text-slate-800">{request.transaction}</strong></span>
              </div>
            </div>
          </div>

          <button
            onClick={onBack}
            className="w-full py-4 bg-indigo-600 hover:bg-indigo-700 text-white font-semibold rounded-xl shadow-lg shadow-indigo-200 transition-all"
          >
            Modify Parameters & Recalculate
          </button>
        </div>
      </div>
    </div>
  );
};
