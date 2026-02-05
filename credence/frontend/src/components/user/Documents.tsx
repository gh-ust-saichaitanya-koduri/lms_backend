import { useState } from "react";
import {
  FileText,
  Upload,
  Eye,
  RefreshCw,
  Trash2,
  CheckCircle,
  Clock,
  AlertCircle,
} from "lucide-react";

interface Document {
  id: string;
  name: string;
  fileName?: string;
  uploadDate?: string;
  status: "verified" | "under-review" | "not-uploaded";
  required: boolean;
}

const Documents = () => {
  const [documents, setDocuments] = useState<Document[]>([
    {
      id: "1",
      name: "Aadhaar Card",
      fileName: "aadhaar_front.pdf",
      uploadDate: "15 Jan 2026",
      status: "verified",
      required: true,
    },
    {
      id: "2",
      name: "PAN Card",
      fileName: "pan_card.pdf",
      uploadDate: "15 Jan 2026",
      status: "verified",
      required: true,
    },
    {
      id: "3",
      name: "Bank Statement (Last 3 months)",
      status: "under-review",
      required: true,
    },
    {
      id: "4",
      name: "Salary Slips (Last 3 months)",
      status: "not-uploaded",
      required: true,
    },
    {
      id: "5",
      name: "Passport Size Photo",
      fileName: "photo.jpg",
      uploadDate: "15 Jan 2026",
      status: "verified",
      required: true,
    },
    {
      id: "6",
      name: "Address Proof",
      status: "not-uploaded",
      required: false,
    },
  ]);

  const handleUpload = (docId: string, file: File | null) => {
    if (file) {
      console.log("File Upload:", {
        documentId: docId,
        fileName: file.name,
        fileSize: file.size,
        fileType: file.type,
        lastModified: new Date(file.lastModified),
      });

      setDocuments((prev) =>
        prev.map((doc) =>
          doc.id === docId
            ? {
                ...doc,
                fileName: file.name,
                uploadDate: new Date().toLocaleDateString("en-GB", {
                  day: "numeric",
                  month: "short",
                  year: "numeric",
                }),
                status: "under-review" as const,
              }
            : doc,
        ),
      );
    }
  };

  const handleView = (doc: Document) => {
    console.log("View Document:", {
      id: doc.id,
      name: doc.name,
      fileName: doc.fileName,
      uploadDate: doc.uploadDate,
      status: doc.status,
    });
  };

  const handleReupload = (docId: string) => {
    console.log("Re-upload Document:", { documentId: docId });
    const input = document.getElementById(`file-${docId}`) as HTMLInputElement;
    if (input) input.click();
  };

  const handleRemove = (docId: string) => {
    console.log("Remove Document:", { documentId: docId });
    setDocuments((prev) =>
      prev.map((doc) =>
        doc.id === docId
          ? {
              ...doc,
              fileName: undefined,
              uploadDate: undefined,
              status: "not-uploaded" as const,
            }
          : doc,
      ),
    );
  };

  const verifiedCount = documents.filter(
    (doc) => doc.status === "verified" && doc.required,
  ).length;
  const requiredCount = documents.filter((doc) => doc.required).length;
  const progressPercentage = Math.round((verifiedCount / requiredCount) * 100);

  const getStatusBadge = (status: Document["status"]) => {
    switch (status) {
      case "verified":
        return (
          <span className="inline-flex items-center gap-1 px-3 py-1 text-xs font-medium text-green-700 bg-green-100 rounded-full">
            <CheckCircle className="w-3 h-3" />
            Verified
          </span>
        );
      case "under-review":
        return (
          <span className="inline-flex items-center gap-1 px-3 py-1 text-xs font-medium text-yellow-700 bg-yellow-100 rounded-full">
            <Clock className="w-3 h-3" />
            Under Review
          </span>
        );
      case "not-uploaded":
        return (
          <span className="inline-flex items-center gap-1 px-3 py-1 text-xs font-medium text-red-700 bg-red-100 rounded-full">
            <AlertCircle className="w-3 h-3" />
            Not Uploaded
          </span>
        );
    }
  };

  return (
    <div className="p-6 max-w-7xl mx-auto">
      {/* KYC Progress Section */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6 mb-6">
        <div className="flex items-center justify-between mb-3">
          <h2 className="text-lg font-semibold text-gray-900">
            KYC Completion
          </h2>
          <span className="text-2xl font-bold text-gray-900">
            {progressPercentage}%
          </span>
        </div>
        <p className="text-sm text-gray-600 mb-3">
          {verifiedCount} of {requiredCount} required documents verified
        </p>
        <div className="w-full bg-gray-200 rounded-full h-2.5">
          <div
            className="bg-blue-600 h-2.5 rounded-full transition-all duration-300"
            style={{ width: `${progressPercentage}%` }}
          />
        </div>
      </div>

      {/* Documents Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 mb-6">
        {documents.map((doc) => (
          <div
            key={doc.id}
            className="bg-white rounded-lg shadow-sm border border-gray-200 p-5 hover:shadow-md transition-shadow"
          >
            <div className="flex items-start justify-between mb-4">
              <div className="flex items-start gap-3">
                <div className="p-2 bg-gray-100 rounded-lg">
                  <FileText className="w-5 h-5 text-gray-700" />
                </div>
                <div>
                  <h3 className="font-medium text-gray-900">
                    {doc.name}
                    {doc.required && (
                      <span className="text-red-500 ml-1">*</span>
                    )}
                  </h3>
                  {doc.uploadDate && (
                    <p className="text-xs text-gray-500 mt-1">
                      Uploaded on {doc.uploadDate}
                    </p>
                  )}
                </div>
              </div>
              {getStatusBadge(doc.status)}
            </div>

            {doc.fileName && (
              <div className="flex items-center gap-2 mb-4 p-2 bg-gray-50 rounded border border-gray-200">
                <FileText className="w-4 h-4 text-gray-500" />
                <span className="text-sm text-gray-700 flex-1 truncate">
                  {doc.fileName}
                </span>
              </div>
            )}

            <div className="flex items-center gap-2">
              {doc.status === "not-uploaded" ? (
                <>
                  <input
                    type="file"
                    id={`file-${doc.id}`}
                    className="hidden"
                    onChange={(e) =>
                      handleUpload(doc.id, e.target.files?.[0] || null)
                    }
                    accept=".pdf,.jpg,.jpeg,.png"
                  />
                  <button
                    onClick={() => {
                      const input = document.getElementById(
                        `file-${doc.id}`,
                      ) as HTMLInputElement;
                      if (input) input.click();
                    }}
                    className="flex-1 inline-flex items-center justify-center gap-2 px-4 py-2 text-sm font-medium text-white bg-gray-900 rounded-lg hover:bg-gray-800 transition-colors"
                  >
                    <Upload className="w-4 h-4" />
                    Upload Document
                  </button>
                </>
              ) : (
                <>
                  <button
                    onClick={() => handleView(doc)}
                    className="flex-1 inline-flex items-center justify-center gap-2 px-4 py-2 text-sm font-medium text-blue-700 bg-blue-50 rounded-lg hover:bg-blue-100 transition-colors"
                  >
                    <Eye className="w-4 h-4" />
                    View
                  </button>
                  <button
                    onClick={() => handleReupload(doc.id)}
                    className="inline-flex items-center justify-center gap-2 px-4 py-2 text-sm font-medium text-yellow-700 bg-yellow-50 rounded-lg hover:bg-yellow-100 transition-colors"
                  >
                    <RefreshCw className="w-4 h-4" />
                    Re-upload
                  </button>
                  <button
                    onClick={() => handleRemove(doc.id)}
                    className="inline-flex items-center justify-center gap-2 px-4 py-2 text-sm font-medium text-red-700 bg-red-50 rounded-lg hover:bg-red-100 transition-colors"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                  <input
                    type="file"
                    id={`file-${doc.id}`}
                    className="hidden"
                    onChange={(e) =>
                      handleUpload(doc.id, e.target.files?.[0] || null)
                    }
                    accept=".pdf,.jpg,.jpeg,.png"
                  />
                </>
              )}
            </div>
          </div>
        ))}
      </div>

      {/* Document Guidelines */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">
          Document Guidelines
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="p-4 bg-gray-50 rounded-lg">
            <h4 className="font-medium text-gray-900 mb-2">
              General Requirements
            </h4>
            <ul className="text-sm text-gray-600 space-y-1">
              <li>• Clear and legible copies</li>
              <li>• File size: Max 5MB</li>
              <li>• Format: PDF, JPG, PNG</li>
            </ul>
          </div>
          <div className="p-4 bg-gray-50 rounded-lg">
            <h4 className="font-medium text-gray-900 mb-2">
              Accepted Documents
            </h4>
            <ul className="text-sm text-gray-600 space-y-1">
              <li>• Original documents only</li>
              <li>• All pages must be visible</li>
              <li>• No alterations allowed</li>
            </ul>
          </div>
          <div className="p-4 bg-gray-50 rounded-lg">
            <h4 className="font-medium text-gray-900 mb-2">Processing Time</h4>
            <ul className="text-sm text-gray-600 space-y-1">
              <li>• Verification: 24-48 hours</li>
              <li>• Issues will be notified</li>
              <li>• Resubmission allowed</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Documents;
