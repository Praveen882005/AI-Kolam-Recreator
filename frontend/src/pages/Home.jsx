import React from "react";

/**
 * Home/Info Page Component
 * Displays information about Kolams and the application
 */
const Home = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 to-blue-50 py-12 px-4">
      <div className="max-w-4xl mx-auto">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-5xl font-bold text-gray-800 mb-4">
            Kolam AI Generator
          </h1>
          <p className="text-xl text-gray-600">
            Analyzing and Recreating Traditional Kolam Designs using Artificial
            Intelligence
          </p>
        </div>

        {/* What is Kolam Section */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h2 className="text-3xl font-bold text-gray-800 mb-4">
            What is a Kolam?
          </h2>
          <p className="text-gray-700 mb-4 leading-relaxed">
            A <strong>Kolam</strong> (also known as Rangoli in other parts of
            India) is a traditional South Indian art form created using rice
            flour, turmeric, or other colored powders. These intricate geometric
            patterns are typically drawn on floors during festivals and special
            occasions, particularly during Tamil New Year and Diwali.
          </p>
          <p className="text-gray-700 mb-4 leading-relaxed">
            Kolams are known for their:
          </p>
          <ul className="list-disc list-inside space-y-2 text-gray-700 mb-4">
            <li>
              <strong>Symmetry:</strong> Precise mathematical patterns with
              vertical, horizontal, or radial symmetry
            </li>
            <li>
              <strong>Dots:</strong> Regularly spaced dots (called{" "}
              <em>Pulli</em>) that form the basis of the design
            </li>
            <li>
              <strong>Curves:</strong> Continuous lines connecting dots without
              lifting the hand (traditionally)
            </li>
            <li>
              <strong>Complexity:</strong> Ranging from simple grid patterns to
              elaborate interlocking designs
            </li>
            <li>
              <strong>Cultural Significance:</strong> Representing prosperity,
              good fortune, and artistic expression
            </li>
          </ul>
        </div>

        {/* Algorithm Section */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h2 className="text-3xl font-bold text-gray-800 mb-4">
            How Our AI Works
          </h2>

          <div className="space-y-6">
            <div className="border-l-4 border-blue-500 pl-4">
              <h3 className="text-xl font-semibold text-gray-800 mb-2">
                1. Image Analysis
              </h3>
              <p className="text-gray-700">
                Our computer vision algorithms analyze uploaded Kolam images
                using edge detection and blob analysis to identify the grid
                structure and design elements.
              </p>
            </div>

            <div className="border-l-4 border-green-500 pl-4">
              <h3 className="text-xl font-semibold text-gray-800 mb-2">
                2. Design Extraction
              </h3>
              <p className="text-gray-700">
                We extract key design principles including dot positions,
                symmetry axes, number of loops, and curve intersections using
                mathematical transformations and pattern recognition.
              </p>
            </div>

            <div className="border-l-4 border-purple-500 pl-4">
              <h3 className="text-xl font-semibold text-gray-800 mb-2">
                3. Pattern Recreation
              </h3>
              <p className="text-gray-700">
                Based on extracted design principles, our algorithm recreates
                the Kolam using rule-based algorithms inspired by traditional
                Kolam drawing conventions. No "black-box" AI—everything is
                explainable!
              </p>
            </div>

            <div className="border-l-4 border-pink-500 pl-4">
              <h3 className="text-xl font-semibold text-gray-800 mb-2">
                4. Visualization
              </h3>
              <p className="text-gray-700">
                The regenerated Kolam is displayed as scalable SVG graphics,
                ready for download, sharing, or printing.
              </p>
            </div>
          </div>
        </div>

        {/* Features Section */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h2 className="text-3xl font-bold text-gray-800 mb-6">Features</h2>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="flex items-start gap-4">
              <svg
                className="w-8 h-8 text-blue-600 flex-shrink-0 mt-1"
                fill="currentColor"
                viewBox="0 0 20 20"
              >
                <path
                  fillRule="evenodd"
                  d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                />
              </svg>
              <div>
                <h4 className="font-semibold text-gray-800">
                  Image Upload & Analysis
                </h4>
                <p className="text-sm text-gray-600">
                  Upload Kolam images and analyze their design principles
                </p>
              </div>
            </div>

            <div className="flex items-start gap-4">
              <svg
                className="w-8 h-8 text-green-600 flex-shrink-0 mt-1"
                fill="currentColor"
                viewBox="0 0 20 20"
              >
                <path
                  fillRule="evenodd"
                  d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                />
              </svg>
              <div>
                <h4 className="font-semibold text-gray-800">
                  Design Extraction
                </h4>
                <p className="text-sm text-gray-600">
                  Extract dots, symmetry, loops, and intersection points
                </p>
              </div>
            </div>

            <div className="flex items-start gap-4">
              <svg
                className="w-8 h-8 text-purple-600 flex-shrink-0 mt-1"
                fill="currentColor"
                viewBox="0 0 20 20"
              >
                <path
                  fillRule="evenodd"
                  d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                />
              </svg>
              <div>
                <h4 className="font-semibold text-gray-800">
                  Kolam Recreation
                </h4>
                <p className="text-sm text-gray-600">
                  Regenerate Kolams with different symmetry types
                </p>
              </div>
            </div>

            <div className="flex items-start gap-4">
              <svg
                className="w-8 h-8 text-pink-600 flex-shrink-0 mt-1"
                fill="currentColor"
                viewBox="0 0 20 20"
              >
                <path
                  fillRule="evenodd"
                  d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                />
              </svg>
              <div>
                <h4 className="font-semibold text-gray-800">Export Options</h4>
                <p className="text-sm text-gray-600">
                  Download as SVG or PNG, print directly
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Technology Section */}
        <div className="bg-white rounded-lg shadow-lg p-8">
          <h2 className="text-3xl font-bold text-gray-800 mb-4">
            Technology Stack
          </h2>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <h3 className="text-lg font-semibold text-gray-800 mb-3">
                Backend
              </h3>
              <ul className="space-y-2 text-gray-700">
                <li>✓ Python Flask REST API</li>
                <li>✓ OpenCV for image processing</li>
                <li>✓ NumPy for mathematical operations</li>
                <li>✓ PIL for image manipulation</li>
              </ul>
            </div>

            <div>
              <h3 className="text-lg font-semibold text-gray-800 mb-3">
                Frontend
              </h3>
              <ul className="space-y-2 text-gray-700">
                <li>✓ React.js for UI</li>
                <li>✓ Tailwind CSS for styling</li>
                <li>✓ SVG rendering and export</li>
                <li>✓ Canvas API for image conversion</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Home;
