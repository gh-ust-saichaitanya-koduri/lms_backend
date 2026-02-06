import { useState, useEffect } from "react";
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
import {
  getAllDocuments,
  uploadDocument,
  deleteDocument,
  DOC_TYPE_MAP,
} from "../../services/documentService";

interface Document {
  id: string;
  name: string;
  fileName?: string;
  uploadDate?: string;
  status: "VERIFIED" | "UNDER_REVIEW" | "NOT_UPLOADED" | "REJECTED";
  required: boolean;
  fileUrl?: string;
}

const Documents = () => {
  const initialDocuments: Document[] = [
    {
      id: "1",
      name: "Aadhaar Card",
      status: "NOT_UPLOADED",
      required: true,
    },
    {
      id: "2",
      name: "PAN Card",
      status: "NOT_UPLOADED",
      required: true,
    },
    {
      id: "3",
      name: "Bank Statement (Last 3 months)",
      status: "NOT_UPLOADED",
      required: true,
    },
    {
      id: "4",
      name: "Salary Slips (Last 3 months)",
      status: "NOT_UPLOADED",
      required: true,
    },
    {
      id: "5",
      name: "Passport Size Photo",
      status: "NOT_UPLOADED",
      required: true,
    },
    {
      id: "6",
      name: "Address Proof",
      status: "NOT_UPLOADED",
      required: false,
    },
  ];

  const [documents, setDocuments] = useState<Document[]>(initialDocuments);
  const [loading, setLoading] = useState(false);
  const [userId] = useState("user_123");
  const [loanId] = useState("loan_456");

  useEffect(() => {
    fetchDocuments();
  }, []);

  const fetchDocuments = async () => {
    try {
      setLoading(true);
      const response = await getAllDocuments(userId, loanId);

      console.log("API Response:", response); // Debug log

      if (
        response.success &&
        response.documents &&
        response.documents.length > 0
      ) {
        const updatedDocs = initialDocuments.map((doc) => {
          const backendDoc = response.documents.find(
            (bd: any) => bd.documentType === DOC_TYPE_MAP[doc.id],
          );

          if (backendDoc) {
            console.log(`Document ${doc.name} status:`, backendDoc.status); // Debug log
            return {
              ...doc,
              fileName: backendDoc.fileName,
              uploadDate: backendDoc.uploadedAt
                ? new Date(backendDoc.uploadedAt).toLocaleDateString("en-GB", {
                    day: "numeric",
                    month: "short",
                    year: "numeric",
                  })
                : undefined,
              status: backendDoc.status.toUpperCase().replace(/-/g, "_"),
              fileUrl: backendDoc.fileUrl,
              required: backendDoc.required ?? doc.required, // ✅ THIS LINE
            };
          }
          return doc;
        });

        console.log("Updated Docs:", updatedDocs); // Debug log
        setDocuments(updatedDocs);
      } else {
        setDocuments(initialDocuments);
      }
    } catch (error: any) {
      console.error("Error fetching documents:", error);
      setDocuments(initialDocuments);
    } finally {
      setLoading(false);
    }
  };

  const handleUpload = async (docId: string, file: File | null) => {
    if (!file) return;

    try {
      setLoading(true);
      const docType = DOC_TYPE_MAP[docId];

      const response = await uploadDocument(userId, loanId, docType, file);

      if (response.success) {
        alert(response.message);
        await fetchDocuments();
      }
    } catch (error: any) {
      console.error("Upload error:", error);
      alert(error.response?.data?.detail || "Upload failed");
    } finally {
      setLoading(false);
    }
  };

  const handleView = async (doc: Document) => {
    if (!doc.fileUrl) {
      alert("Document URL not available");
      return;
    }

    try {
      const response = await fetch(doc.fileUrl);
      if (!response.ok) {
        throw new Error("Failed to fetch document");
      }

      const blob = await response.blob();
      const blobUrl = URL.createObjectURL(blob);
      window.open(blobUrl, "_blank");
    } catch (err) {
      console.error("Preview failed", err);
      alert("Unable to preview document");
    }
  };

  const handleReupload = (docId: string) => {
    const input = document.getElementById(`file-${docId}`) as HTMLInputElement;
    if (input) input.click();
  };

  const handleRemove = async (docId: string) => {
    if (!window.confirm("Are you sure you want to delete this document?")) {
      return;
    }

    try {
      setLoading(true);
      const docType = DOC_TYPE_MAP[docId];

      const response = await deleteDocument(userId, loanId, docType);

      if (response.success) {
        alert(response.message);
        await fetchDocuments();
      }
    } catch (error: any) {
      console.error("Delete error:", error);
      alert(error.response?.data?.detail || "Delete failed");
    } finally {
      setLoading(false);
    }
  };

  // Calculate verified count and progress
  const verifiedCount = documents.filter(
    (doc) => doc.status === "VERIFIED",
  ).length;

  const requiredCount = documents.length;

  const progressPercentage =
    requiredCount > 0 ? Math.round((verifiedCount / requiredCount) * 100) : 0;

  // Debug logs
  console.log("Verified Count:", verifiedCount);
  console.log("Required Count:", requiredCount);
  console.log("Progress Percentage:", progressPercentage);
  console.log(
    "Current Documents Status:",
    documents.map((d) => ({
      name: d.name,
      status: d.status,
      required: d.required,
    })),
  );

  const getStatusBadge = (status: Document["status"]) => {
    switch (status) {
      case "VERIFIED":
        return (
          <span className="inline-flex items-center gap-1 px-3 py-1 text-xs font-medium text-green-700 bg-green-100 rounded-full">
            <CheckCircle className="w-3 h-3" />
            Verified
          </span>
        );
      case "UNDER_REVIEW":
        return (
          <span className="inline-flex items-center gap-1 px-3 py-1 text-xs font-medium text-yellow-700 bg-yellow-100 rounded-full">
            <Clock className="w-3 h-3" />
            Under Review
          </span>
        );
      case "REJECTED":
        return (
          <span className="inline-flex items-center gap-1 px-3 py-1 text-xs font-medium text-red-700 bg-red-100 rounded-full">
            <AlertCircle className="w-3 h-3" />
            Rejected
          </span>
        );
      case "NOT_UPLOADED":
        return (
          <span className="inline-flex items-center gap-1 px-3 py-1 text-xs font-medium text-gray-700 bg-gray-100 rounded-full">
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

      {loading && (
        <div className="bg-blue-50 border border-blue-200 text-blue-700 px-4 py-3 rounded mb-4">
          Processing...
        </div>
      )}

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
              {doc.status === "NOT_UPLOADED" ? (
                <>
                  <input
                    type="file"
                    id={`file-${doc.id}`}
                    className="hidden"
                    onChange={(e) =>
                      handleUpload(doc.id, e.target.files?.[0] || null)
                    }
                    accept=".pdf,.jpg,.jpeg,.png"
                    disabled={loading}
                  />
                  <button
                    onClick={() => {
                      const input = document.getElementById(
                        `file-${doc.id}`,
                      ) as HTMLInputElement;
                      if (input) input.click();
                    }}
                    disabled={loading}
                    className="flex-1 inline-flex items-center justify-center gap-2 px-4 py-2 text-sm font-medium text-white bg-gray-900 rounded-lg hover:bg-gray-800 transition-colors disabled:opacity-50"
                  >
                    <Upload className="w-4 h-4" />
                    Upload Document
                  </button>
                </>
              ) : (
                <>
                  <button
                    onClick={() => handleView(doc)}
                    disabled={loading}
                    className="flex-1 inline-flex items-center justify-center gap-2 px-4 py-2 text-sm font-medium text-blue-700 bg-blue-50 rounded-lg hover:bg-blue-100 transition-colors disabled:opacity-50"
                  >
                    <Eye className="w-4 h-4" />
                    View
                  </button>
                  <button
                    onClick={() => handleReupload(doc.id)}
                    disabled={loading}
                    className="inline-flex items-center justify-center gap-2 px-4 py-2 text-sm font-medium text-yellow-700 bg-yellow-50 rounded-lg hover:bg-yellow-100 transition-colors disabled:opacity-50"
                  >
                    <RefreshCw className="w-4 h-4" />
                    Re-upload
                  </button>
                  <button
                    onClick={() => handleRemove(doc.id)}
                    disabled={loading}
                    className="inline-flex items-center justify-center gap-2 px-4 py-2 text-sm font-medium text-red-700 bg-red-50 rounded-lg hover:bg-red-100 transition-colors disabled:opacity-50"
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
                    disabled={loading}
                  />
                </>
              )}
            </div>
          </div>
        ))}
      </div>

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
