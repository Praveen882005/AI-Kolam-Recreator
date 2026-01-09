import React, { useState } from "react";
import { regenerateFromAnalysis, generateFromDotCount } from "../api";

/**
 * Analysis Results component
 * Displays extracted Kolam design principles and provides regeneration options
 */
const AnalysisResult = ({
  analysis,
  onGenerateStart,
  onGenerateComplete,
  onError,
}) => {
  const [selectedSymmetry, setSelectedSymmetry] = useState("vertical");
  const [isGenerating, setIsGenerating] = useState(false);
  const [dotCountInput, setDotCountInput] = useState("");
  const [useCustomDots, setUseCustomDots] = useState(false);

  const symmetryOptions = ["none", "vertical", "horizontal", "radial"];

  const handleRegenerate = async () => {
    if (!analysis?.image_id) {
      onError("No analysis data available");
      return;
    }

    setIsGenerating(true);
    onGenerateStart?.();

    try {
      const svgContent = await regenerateFromAnalysis(
        analysis.image_id,
        selectedSymmetry,
        "svg"
      );
      onGenerateComplete?.(svgContent);
      onError("");
    } catch (error) {
      onError(`Generation failed: ${error.message || "Unknown error"}`);
    } finally {
      setIsGenerating(false);
    }
  };

  const handleGenerateFromDots = async () => {
    if (!dotCountInput || isNaN(dotCountInput)) {
      onError("Please enter a valid dot count");
      return;
    }

    setIsGenerating(true);
    onGenerateStart?.();

    try {
      const svgContent = await generateFromDotCount(
        parseInt(dotCountInput),
        selectedSymmetry
      );
      onGenerateComplete?.(svgContent);
      onError("");
    } catch (error) {
      onError(`Generation failed: ${error.message || "Unknown error"}`);
    } finally {
      setIsGenerating(false);
    }
  };

  if (!analysis) {
    return null;
  }

  const principles = analysis.design_principles || {};
  const gridSize = analysis.grid_size || {};

  return (
    <div className="w-full max-w-2xl mx-auto p-6 bg-white rounded-lg shadow-lg">
      <h2 className="text-2xl font-bold mb-4 text-gray-800">
        Kolam Analysis Results
      </h2>

      {/* Design Principles Display */}
      <div className="grid grid-cols-2 gap-4 mb-6">
        <div className="bg-blue-50 p-4 rounded">
          <p className="text-sm text-gray-600">Grid Size</p>
          <p className="text-xl font-bold text-blue-600">
            {gridSize.rows} × {gridSize.cols}
          </p>
        </div>
        <div className="bg-green-50 p-4 rounded">
          <p className="text-sm text-gray-600">Total Dots</p>
          <p className="text-xl font-bold text-green-600">
            {analysis.dot_count}
          </p>
        </div>
        <div className="bg-purple-50 p-4 rounded">
          <p className="text-sm text-gray-600">Loops</p>
          <p className="text-xl font-bold text-purple-600">
            {principles.loops || 0}
          </p>
        </div>
        <div className="bg-pink-50 p-4 rounded">
          <p className="text-sm text-gray-600">Intersections</p>
          <p className="text-xl font-bold text-pink-600">
            {principles.intersections || 0}
          </p>
        </div>
      </div>

      {/* Symmetry Analysis */}
      <div className="mb-6 p-4 bg-gray-50 rounded">
        <h3 className="text-lg font-semibold mb-2 text-gray-700">
          Symmetry Type
        </h3>
        <div className="flex flex-wrap gap-2">
          {principles.symmetry?.map((sym) => (
            <span
              key={sym}
              className="px-3 py-1 bg-blue-200 text-blue-800 rounded-full text-sm font-medium capitalize"
            >
              {sym}
            </span>
          ))}
        </div>
      </div>

      {/* Regeneration Options */}
      <div className="space-y-4">
        <h3 className="text-lg font-semibold text-gray-700">
          Regenerate Kolam
        </h3>

        {/* Symmetry Selection */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Select Symmetry Type
          </label>
          <select
            value={selectedSymmetry}
            onChange={(e) => setSelectedSymmetry(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            {symmetryOptions.map((opt) => (
              <option key={opt} value={opt}>
                {opt.charAt(0).toUpperCase() + opt.slice(1)}
              </option>
            ))}
          </select>
        </div>

        {/* Regenerate from Analysis */}
        <button
          onClick={handleRegenerate}
          disabled={isGenerating}
          className="w-full px-4 py-2 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 disabled:bg-gray-400 transition"
        >
          {isGenerating ? "Generating..." : "Recreate from Analysis"}
        </button>

        {/* Divider */}
        <div className="border-t-2 border-gray-300 my-4"></div>

        {/* Generate from Dot Count */}
        <div className="space-y-2">
          <label className="flex items-center gap-2">
            <input
              type="checkbox"
              checked={useCustomDots}
              onChange={(e) => setUseCustomDots(e.target.checked)}
              className="w-4 h-4"
            />
            <span className="text-sm font-medium text-gray-700">
              Generate from custom dot count
            </span>
          </label>

          {useCustomDots && (
            <div className="flex gap-2">
              <input
                type="number"
                min="4"
                max="100"
                value={dotCountInput}
                onChange={(e) => setDotCountInput(e.target.value)}
                placeholder="Enter dot count (e.g., 25)"
                className="flex-1 px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
              <button
                onClick={handleGenerateFromDots}
                disabled={isGenerating}
                className="px-4 py-2 bg-green-600 text-white rounded-lg font-medium hover:bg-green-700 disabled:bg-gray-400 transition"
              >
                Generate
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default AnalysisResult;
