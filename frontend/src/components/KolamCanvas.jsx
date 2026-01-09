import React, { useRef, useState } from "react";

/**
 * Kolam Canvas Component
 * Displays the generated Kolam design and provides download functionality
 */
const KolamCanvas = ({ svgContent, onError }) => {
  const canvasRef = useRef(null);
  const [isDownloading, setIsDownloading] = useState(false);

  const handleDownloadSVG = () => {
    if (!svgContent) {
      onError?.("No Kolam to download");
      return;
    }

    try {
      const element = document.createElement("a");
      const file = new Blob([svgContent], { type: "image/svg+xml" });
      element.href = URL.createObjectURL(file);
      element.download = `kolam_${new Date().getTime()}.svg`;
      document.body.appendChild(element);
      element.click();
      document.body.removeChild(element);
      URL.revokeObjectURL(element.href);
    } catch (error) {
      onError?.(`Download failed: ${error.message}`);
    }
  };

  const handleDownloadPNG = async () => {
    if (!svgContent) {
      onError?.("No Kolam to download");
      return;
    }

    setIsDownloading(true);
    try {
      // Create a canvas from SVG
      const canvas = document.createElement("canvas");
      const ctx = canvas.getContext("2d");
      const img = new Image();

      img.onload = () => {
        canvas.width = img.width;
        canvas.height = img.height;
        ctx.fillStyle = "white";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        ctx.drawImage(img, 0, 0);

        // Download PNG
        canvas.toBlob((blob) => {
          const element = document.createElement("a");
          element.href = URL.createObjectURL(blob);
          element.download = `kolam_${new Date().getTime()}.png`;
          document.body.appendChild(element);
          element.click();
          document.body.removeChild(element);
          URL.revokeObjectURL(element.href);
          setIsDownloading(false);
        });
      };

      img.src = `data:image/svg+xml;base64,${btoa(svgContent)}`;
    } catch (error) {
      onError?.(`PNG download failed: ${error.message}`);
      setIsDownloading(false);
    }
  };

  const handlePrint = () => {
    if (!svgContent) {
      onError?.("No Kolam to print");
      return;
    }

    const printWindow = window.open("", "", "height=600,width=800");
    printWindow.document.write(
      "<html><head><title>Kolam Design</title></head><body>"
    );
    printWindow.document.write(svgContent);
    printWindow.document.write("</body></html>");
    printWindow.document.close();
    printWindow.print();
  };

  return (
    <div className="w-full max-w-2xl mx-auto p-6 bg-white rounded-lg shadow-lg">
      <h2 className="text-2xl font-bold mb-4 text-gray-800">Generated Kolam</h2>

      {/* SVG Display */}
      {svgContent ? (
        <div className="mb-4 border border-gray-300 rounded-lg overflow-auto bg-gray-50 flex items-center justify-center min-h-96">
          <div
            dangerouslySetInnerHTML={{ __html: svgContent }}
            className="p-4"
          />
        </div>
      ) : (
        <div className="mb-4 border border-dashed border-gray-400 rounded-lg p-12 text-center bg-gray-50">
          <svg
            className="w-16 h-16 mx-auto text-gray-400 mb-2"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M7 21h10a2 2 0 002-2V9.414a1 1 0 00-.293-.707l-5.414-5.414A1 1 0 0012.586 3H7a2 2 0 00-2 2v14a2 2 0 002 2z"
            />
          </svg>
          <p className="text-gray-500">Generate a Kolam to see preview here</p>
        </div>
      )}

      {/* Download and Action Buttons */}
      {svgContent && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
          <button
            onClick={handleDownloadSVG}
            className="px-4 py-2 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 transition flex items-center justify-center gap-2"
          >
            <svg
              className="w-4 h-4"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"
              />
            </svg>
            Download SVG
          </button>

          <button
            onClick={handleDownloadPNG}
            disabled={isDownloading}
            className="px-4 py-2 bg-green-600 text-white rounded-lg font-medium hover:bg-green-700 disabled:bg-gray-400 transition flex items-center justify-center gap-2"
          >
            <svg
              className="w-4 h-4"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"
              />
            </svg>
            {isDownloading ? "Converting..." : "Download PNG"}
          </button>

          <button
            onClick={handlePrint}
            className="px-4 py-2 bg-purple-600 text-white rounded-lg font-medium hover:bg-purple-700 transition flex items-center justify-center gap-2"
          >
            <svg
              className="w-4 h-4"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4"
              />
            </svg>
            Print
          </button>
        </div>
      )}
    </div>
  );
};

export default KolamCanvas;
