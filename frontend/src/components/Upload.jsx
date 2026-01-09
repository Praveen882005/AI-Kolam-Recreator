import React, { useRef, useState } from "react";
import { uploadImage } from "../api";

/**
 * Upload component for Kolam image upload
 * Handles image selection, preview, and upload to backend
 */
const Upload = ({ onImageUploaded, onError }) => {
  const fileInputRef = useRef(null);
  const [preview, setPreview] = useState(null);
  const [isUploading, setIsUploading] = useState(false);
  const [fileName, setFileName] = useState("");

  const handleFileSelect = (event) => {
    const file = event.target.files?.[0];
    if (!file) return;

    // Validate file type
    if (
      !["image/jpeg", "image/png", "image/gif", "image/bmp"].includes(file.type)
    ) {
      onError("Please select a valid image file (JPG, PNG, GIF, BMP)");
      return;
    }

    // Create preview
    const reader = new FileReader();
    reader.onload = (e) => {
      setPreview(e.target?.result);
      setFileName(file.name);
    };
    reader.readAsDataURL(file);

    // Upload to backend
    handleUpload(file);
  };

  const handleUpload = async (file) => {
    setIsUploading(true);
    try {
      const result = await uploadImage(file);
      onImageUploaded(result);
      onError(""); // Clear any previous errors
    } catch (error) {
      onError(`Upload failed: ${error.message || "Unknown error"}`);
      setPreview(null);
      setFileName("");
    } finally {
      setIsUploading(false);
    }
  };

  const handleButtonClick = () => {
    fileInputRef.current?.click();
  };

  return (
    <div className="w-full max-w-md mx-auto p-6 bg-white rounded-lg shadow-lg">
      <h2 className="text-2xl font-bold mb-4 text-gray-800">
        Upload Kolam Image
      </h2>

      <div
        onClick={handleButtonClick}
        className="border-2 border-dashed border-blue-400 rounded-lg p-8 text-center cursor-pointer hover:border-blue-600 hover:bg-blue-50 transition"
      >
        <input
          ref={fileInputRef}
          type="file"
          accept="image/*"
          onChange={handleFileSelect}
          className="hidden"
        />

        {preview ? (
          <div className="space-y-3">
            <img
              src={preview}
              alt="preview"
              className="max-h-40 mx-auto rounded"
            />
            <p className="text-sm text-gray-600 font-medium">{fileName}</p>
          </div>
        ) : (
          <div className="space-y-2">
            <svg
              className="w-12 h-12 mx-auto text-gray-400"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M12 4v16m8-8H4"
              />
            </svg>
            <p className="text-gray-600">Click to upload or drag and drop</p>
            <p className="text-xs text-gray-500">
              Supported: JPG, PNG, GIF, BMP
            </p>
          </div>
        )}
      </div>

      <button
        onClick={handleButtonClick}
        disabled={isUploading}
        className="w-full mt-4 px-4 py-2 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 disabled:bg-gray-400 transition"
      >
        {isUploading ? "Uploading..." : "Select Image"}
      </button>
    </div>
  );
};

export default Upload;
