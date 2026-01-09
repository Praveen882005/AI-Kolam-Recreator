import React, { useState } from "react";
import Upload from "../components/Upload";
import AnalysisResult from "../components/AnalysisResult";
import KolamCanvas from "../components/KolamCanvas";
import { analyzeImage, getImagePreview } from "../api";

/**
 * Generator Page Component
 * Main page for uploading, analyzing, and generating Kolams
 */
const Generator = () => {
  const [uploadedImage, setUploadedImage] = useState(null);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [generatedKolam, setGeneratedKolam] = useState(null);
  const [error, setError] = useState("");
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [uploadedImageUrl, setUploadedImageUrl] = useState(null);

  const handleImageUploaded = (result) => {
    setUploadedImage(result);
    setUploadedImageUrl(getImagePreview(result.image_id));
    setAnalysisResult(null);
    setGeneratedKolam(null);

    // Auto-analyze
    handleAnalyze(result.image_id);
  };

  const handleAnalyze = async (imageId) => {
    if (!imageId) {
      setError("No image ID provided");
      return;
    }

    setIsAnalyzing(true);
    setError("");

    try {
      const result = await analyzeImage(imageId);
      setAnalysisResult(result);
      setError("");
    } catch (err) {
      setError(`Analysis failed: ${err.message || "Unknown error"}`);
      setAnalysisResult(null);
    } finally {
      setIsAnalyzing(false);
    }
  };

  const handleGenerateStart = () => {
    setGeneratedKolam(null);
  };

  const handleGenerateComplete = (svgContent) => {
    setGeneratedKolam(svgContent);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-purple-50 py-8 px-4">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-800 mb-2">
            Kolam Generator
          </h1>
          <p className="text-lg text-gray-600">
            Upload, Analyze, and Regenerate Kolam Designs
          </p>
        </div>

        {/* Error Display */}
        {error && (
          <div className="mb-6 p-4 bg-red-50 border border-red-300 rounded-lg text-red-700">
            <div className="flex items-start">
              <svg
                className="w-5 h-5 mr-3 mt-0.5 flex-shrink-0"
                fill="currentColor"
                viewBox="0 0 20 20"
              >
                <path
                  fillRule="evenodd"
                  d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z"
                />
              </svg>
              <span>{error}</span>
            </div>
          </div>
        )}

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Column - Upload */}
          <div>
            <Upload onImageUploaded={handleImageUploaded} onError={setError} />

            {/* Uploaded Image Preview */}
            {uploadedImageUrl && (
              <div className="mt-6 p-6 bg-white rounded-lg shadow-lg">
                <h3 className="text-lg font-semibold text-gray-800 mb-3">
                  Uploaded Image
                </h3>
                <img
                  src={uploadedImageUrl}
                  alt="Uploaded Kolam"
                  className="w-full h-auto rounded border border-gray-300"
                />
                {isAnalyzing && (
                  <div className="mt-3 flex items-center justify-center">
                    <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
                    <span className="ml-2 text-gray-600">Analyzing...</span>
                  </div>
                )}
              </div>
            )}
          </div>

          {/* Middle Column - Analysis */}
          <div>
            {analysisResult && (
              <AnalysisResult
                analysis={analysisResult}
                onGenerateStart={handleGenerateStart}
                onGenerateComplete={handleGenerateComplete}
                onError={setError}
              />
            )}
          </div>

          {/* Right Column - Generated Kolam */}
          <div>
            <KolamCanvas svgContent={generatedKolam} onError={setError} />
          </div>
        </div>

        {/* Instructions */}
        {!uploadedImage && (
          <div className="mt-12 max-w-3xl mx-auto bg-blue-50 rounded-lg p-8 border border-blue-200">
            <h2 className="text-2xl font-semibold text-gray-800 mb-4">
              How to Use
            </h2>
            <ol className="space-y-3 text-gray-700">
              <li className="flex items-start gap-3">
                <span className="flex-shrink-0 w-6 h-6 rounded-full bg-blue-600 text-white flex items-center justify-center text-sm font-bold">
                  1
                </span>
                <span>Upload a Kolam image (JPG, PNG, etc.)</span>
              </li>
              <li className="flex items-start gap-3">
                <span className="flex-shrink-0 w-6 h-6 rounded-full bg-blue-600 text-white flex items-center justify-center text-sm font-bold">
                  2
                </span>
                <span>
                  The system automatically analyzes the design principles (dots,
                  symmetry, loops, intersections)
                </span>
              </li>
              <li className="flex items-start gap-3">
                <span className="flex-shrink-0 w-6 h-6 rounded-full bg-blue-600 text-white flex items-center justify-center text-sm font-bold">
                  3
                </span>
                <span>
                  Select a symmetry type and click "Recreate from Analysis" to
                  regenerate the Kolam
                </span>
              </li>
              <li className="flex items-start gap-3">
                <span className="flex-shrink-0 w-6 h-6 rounded-full bg-blue-600 text-white flex items-center justify-center text-sm font-bold">
                  4
                </span>
                <span>
                  Download the generated Kolam as SVG or PNG, or print it
                  directly
                </span>
              </li>
            </ol>
          </div>
        )}
      </div>
    </div>
  );
};

export default Generator;
