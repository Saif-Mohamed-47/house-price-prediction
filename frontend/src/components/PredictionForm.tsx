import React, { useState } from 'react';
import type { PredictionRequest, PredictionResponse } from '../types/prediction';
import { predictHousePrice } from '../api/predictionClient';
import locationsData from '../data/locations.json';
import { Building, MapPin, Layers, Bath, Home, ArrowRight, Loader2, AlertCircle } from 'lucide-react';

interface PredictionFormProps {
  onResult: (result: PredictionResponse, request: PredictionRequest) => void;
}

export const PredictionForm: React.FC<PredictionFormProps> = ({ onResult }) => {
  const [formData, setFormData] = useState<PredictionRequest>({
    location: locationsData[0] || 'thane',
    carpet_area_sqft: 1000,
    floor_num: 2,
    bathroom: 2,
    balcony: 1,
    furnishing: 'Semi-Furnished',
    transaction: 'Resale',
    ownership: 'Freehold',
    facing: 'East'
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: ['carpet_area_sqft', 'floor_num', 'bathroom', 'balcony'].includes(name) 
        ? parseFloat(value) || 0 
        : value
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    if (formData.carpet_area_sqft <= 0) {
      setError('Carpet area must be greater than 0 sqft.');
      return;
    }
    if (!formData.location) {
      setError('Please select a valid location.');
      return;
    }

    setLoading(true);
    try {
      const result = await predictHousePrice(formData);
      onResult(result, formData);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to connect to backend server. Make sure FastAPI is running on port 8000.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white shadow-xl rounded-2xl p-8 border border-slate-100 max-w-3xl mx-auto">
      <div className="flex items-center space-x-3 mb-6 pb-4 border-b border-slate-100">
        <div className="p-3 bg-indigo-50 text-indigo-600 rounded-xl">
          <Home className="w-6 h-6" />
        </div>
        <div>
          <h2 className="text-xl font-bold text-slate-900">Property Details</h2>
          <p className="text-sm text-slate-500">Enter property specifications to estimate market price</p>
        </div>
      </div>

      {error && (
        <div className="mb-6 p-4 bg-red-50 border border-red-200 text-red-700 rounded-xl flex items-center space-x-3 text-sm">
          <AlertCircle className="w-5 h-5 flex-shrink-0" />
          <span>{error}</span>
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-6">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Location */}
          <div>
            <label className="block text-sm font-semibold text-slate-700 mb-2 flex items-center space-x-2">
              <MapPin className="w-4 h-4 text-indigo-500" />
              <span>Location</span>
            </label>
            <select
              name="location"
              value={formData.location}
              onChange={handleChange}
              className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:bg-white transition-all text-slate-800"
            >
              {locationsData.map((loc: string) => (
                <option key={loc} value={loc}>
                  {loc.charAt(0).toUpperCase() + loc.slice(1)}
                </option>
              ))}
            </select>
          </div>

          {/* Carpet Area */}
          <div>
            <label className="block text-sm font-semibold text-slate-700 mb-2 flex items-center space-x-2">
              <Building className="w-4 h-4 text-indigo-500" />
              <span>Carpet Area (sqft)</span>
            </label>
            <input
              type="number"
              name="carpet_area_sqft"
              min="100"
              max="20000"
              step="10"
              value={formData.carpet_area_sqft}
              onChange={handleChange}
              required
              className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:bg-white transition-all text-slate-800"
            />
          </div>

          {/* Floor Number */}
          <div>
            <label className="block text-sm font-semibold text-slate-700 mb-2 flex items-center space-x-2">
              <Layers className="w-4 h-4 text-indigo-500" />
              <span>Floor Number (0=Ground, -1=Basement)</span>
            </label>
            <input
              type="number"
              name="floor_num"
              min="-1"
              max="100"
              value={formData.floor_num}
              onChange={handleChange}
              required
              className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:bg-white transition-all text-slate-800"
            />
          </div>

          {/* Bathrooms */}
          <div>
            <label className="block text-sm font-semibold text-slate-700 mb-2 flex items-center space-x-2">
              <Bath className="w-4 h-4 text-indigo-500" />
              <span>Bathrooms</span>
            </label>
            <input
              type="number"
              name="bathroom"
              min="1"
              max="10"
              value={formData.bathroom}
              onChange={handleChange}
              required
              className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:bg-white transition-all text-slate-800"
            />
          </div>

          {/* Balconies */}
          <div>
            <label className="block text-sm font-semibold text-slate-700 mb-2">Balconies</label>
            <input
              type="number"
              name="balcony"
              min="0"
              max="10"
              value={formData.balcony}
              onChange={handleChange}
              required
              className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:bg-white transition-all text-slate-800"
            />
          </div>

          {/* Furnishing */}
          <div>
            <label className="block text-sm font-semibold text-slate-700 mb-2">Furnishing Status</label>
            <select
              name="furnishing"
              value={formData.furnishing}
              onChange={handleChange}
              className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:bg-white transition-all text-slate-800"
            >
              <option value="Unfurnished">Unfurnished</option>
              <option value="Semi-Furnished">Semi-Furnished</option>
              <option value="Furnished">Furnished</option>
            </select>
          </div>

          {/* Transaction */}
          <div>
            <label className="block text-sm font-semibold text-slate-700 mb-2">Transaction Type</label>
            <select
              name="transaction"
              value={formData.transaction}
              onChange={handleChange}
              className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:bg-white transition-all text-slate-800"
            >
              <option value="Resale">Resale</option>
              <option value="New Property">New Property</option>
            </select>
          </div>

          {/* Ownership */}
          <div>
            <label className="block text-sm font-semibold text-slate-700 mb-2">Ownership</label>
            <select
              name="ownership"
              value={formData.ownership}
              onChange={handleChange}
              className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:bg-white transition-all text-slate-800"
            >
              <option value="Freehold">Freehold</option>
              <option value="Leasehold">Leasehold</option>
              <option value="Co-operative Society">Co-operative Society</option>
              <option value="Power of Attorney">Power of Attorney</option>
            </select>
          </div>

          {/* Facing */}
          <div>
            <label className="block text-sm font-semibold text-slate-700 mb-2">Facing Direction</label>
            <select
              name="facing"
              value={formData.facing}
              onChange={handleChange}
              className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:bg-white transition-all text-slate-800"
            >
              <option value="East">East</option>
              <option value="North">North</option>
              <option value="West">West</option>
              <option value="South">South</option>
              <option value="North-East">North-East</option>
              <option value="North-West">North-West</option>
              <option value="South-East">South-East</option>
              <option value="South-West">South-West</option>
            </select>
          </div>
        </div>

        <div className="pt-4">
          <button
            type="submit"
            disabled={loading}
            className="w-full py-4 bg-gradient-to-r from-indigo-600 to-violet-600 hover:from-indigo-700 hover:to-violet-700 text-white font-semibold rounded-xl shadow-lg shadow-indigo-200 flex items-center justify-center space-x-2 transition-all disabled:opacity-50"
          >
            {loading ? (
              <>
                <Loader2 className="w-5 h-5 animate-spin" />
                <span>Estimating Price...</span>
              </>
            ) : (
              <>
                <span>Predict House Price</span>
                <ArrowRight className="w-5 h-5" />
              </>
            )}
          </button>
        </div>
      </form>
    </div>
  );
};
