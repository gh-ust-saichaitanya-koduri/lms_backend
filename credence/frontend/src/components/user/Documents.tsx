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
  ChevronDown,
  ChevronUp,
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
  category: string;
}

interface LoanCategory {
  id: string;
  title: string;
  description: string;
  expanded: boolean;
}

const Documents = () => {
  const initialDocuments: Document[] = [
    // KYC Documents (Required for all loans)
    {
      id: "1",
      name: "Aadhaar Card",
      status: "NOT_UPLOADED",
      required: true,
      category: "kyc",
    },
    {
      id: "2",
      name: "PAN Card",
      status: "NOT_UPLOADED",
      required: true,
      category: "kyc",
    },
    {
      id: "3",
      name: "Bank Statement (Last 3 months)",
      status: "NOT_UPLOADED",
      required: true,
      category: "kyc",
    },
    {
      id: "4",
      name: "Salary Slips (Last 3 months)",
      status: "NOT_UPLOADED",
      required: true,
      category: "kyc",
    },
    {
      id: "5",
      name: "Passport Size Photo",
      status: "NOT_UPLOADED",
      required: true,
      category: "kyc",
    },

    // Education Loan Document
    {
      id: "7",
      name: "Admission Letter / Fee Receipt",
      status: "NOT_UPLOADED",
      required: false,
      category: "education",
    },

    // Home Loan Document
    {
      id: "8",
      name: "Sale Agreement (Ownership Transfer)",
      status: "NOT_UPLOADED",
      required: false,
      category: "home",
    },

    // Consumer Durable Loan Document
    {
      id: "9",
      name: "Product Quotation / Payment Slip",
      status: "NOT_UPLOADED",
      required: false,
      category: "consumer",
    },
  ];

  const [documents, setDocuments] = useState<Document[]>(initialDocuments);
  const [loading, setLoading] = useState(false);
  const [userId] = useState("user_123");
  const [loanId] = useState("loan_456");

  const [categories, setCategories] = useState<LoanCategory[]>([
    {
      id: "kyc",
      title: "KYC Documents (Personal Loan)",
      description:
        "Complete these 5 documents to be eligible for Personal Loan",
      expanded: true,
    },
    {
      id: "education",
      title: "Education Loan",
      description: "Additional document required for Education Loan",
      expanded: false,
    },
    {
      id: "home",
      title: "Home Loan",
      description: "Additional document required for Home Loan",
      expanded: false,
    },
    {
      id: "consumer",
      title: "Consumer Durable Loan",
      description: "Additional document required for Consumer Durable Loan",
      expanded: false,
    },
  ]);

  useEffect(() => {
    fetchDocuments();
  }, []);

  const toggleCategory = (categoryId: string) => {
    setCategories((prev) =>
      prev.map((cat) =>
        cat.id === categoryId ? { ...cat, expanded: !cat.expanded } : cat,
      ),
    );
  };

  const fetchDocuments = async () => {
    try {
      setLoading(true);
      const response = await getAllDocuments(userId, loanId);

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
            };
          }
          return doc;
        });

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
      window.open(doc.fileUrl, "_blank");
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

  // Calculate KYC progress (only for KYC documents)
  const kycDocuments = documents.filter((doc) => doc.category === "kyc");
  const kycVerifiedCount = kycDocuments.filter(
    (doc) => doc.status === "VERIFIED",
  ).length;
  const kycRequiredCount = kycDocuments.length;
  const kycProgressPercentage =
    kycRequiredCount > 0
      ? Math.round((kycVerifiedCount / kycRequiredCount) * 100)
      : 0;

  // Check if eligible for Personal Loan
  const isEligibleForPersonalLoan = kycVerifiedCount === kycRequiredCount;

  // Get documents by category
  const getDocumentsByCategory = (categoryId: string) => {
    return documents.filter((doc) => doc.category === categoryId);
  };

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
            KYC Completion Status
          </h2>
          <span className="text-2xl font-bold text-gray-900">
            {kycProgressPercentage}%
          </span>
        </div>
        <p className="text-sm text-gray-600 mb-3">
          {kycVerifiedCount} of {kycRequiredCount} KYC documents verified
        </p>
        <div className="w-full bg-gray-200 rounded-full h-2.5 mb-4">
          <div
            className="bg-blue-600 h-2.5 rounded-full transition-all duration-300"
            style={{ width: `${kycProgressPercentage}%` }}
          />
        </div>

        {isEligibleForPersonalLoan ? (
          <div className="flex items-center gap-2 text-sm text-green-700 bg-green-50 px-4 py-2 rounded-lg">
            <CheckCircle className="w-4 h-4" />
            <span className="font-medium">
              Congratulations! You are eligible for Personal Loan
            </span>
          </div>
        ) : (
          <div className="flex items-center gap-2 text-sm text-amber-700 bg-amber-50 px-4 py-2 rounded-lg">
            <Clock className="w-4 h-4" />
            <span className="font-medium">
              Complete all KYC documents to become eligible for Personal Loan
            </span>
          </div>
        )}
      </div>

      {loading && (
        <div className="bg-blue-50 border border-blue-200 text-blue-700 px-4 py-3 rounded mb-4">
          Processing...
        </div>
      )}

      {/* Loan Categories with Dropdowns */}
      <div className="space-y-4 mb-6">
        {categories.map((category) => {
          const categoryDocs = getDocumentsByCategory(category.id);
          const categoryVerifiedCount = categoryDocs.filter(
            (doc) => doc.status === "VERIFIED",
          ).length;
          const categoryTotalCount = categoryDocs.length;

          return (
            <div
              key={category.id}
              className="bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden"
            >
              {/* Category Header */}
              <button
                onClick={() => toggleCategory(category.id)}
                className="w-full px-6 py-4 flex items-center justify-between hover:bg-gray-50 transition-colors"
              >
                <div className="flex items-center gap-4 flex-1">
                  <div>
                    <h3 className="text-lg font-semibold text-gray-900 text-left">
                      {category.title}
                    </h3>
                    <p className="text-sm text-gray-600 text-left mt-1">
                      {category.description}
                    </p>
                  </div>
                </div>

                <div className="flex items-center gap-4">
                  <div className="text-right">
                    <span className="text-sm font-medium text-gray-900">
                      {categoryVerifiedCount}/{categoryTotalCount} Verified
                    </span>
                  </div>
                  {category.expanded ? (
                    <ChevronUp className="w-5 h-5 text-gray-500" />
                  ) : (
                    <ChevronDown className="w-5 h-5 text-gray-500" />
                  )}
                </div>
              </button>

              {/* Category Documents */}
              {category.expanded && (
                <div className="border-t border-gray-200 p-6 bg-gray-50">
                  <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
                    {categoryDocs.map((doc) => (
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
                                  handleUpload(
                                    doc.id,
                                    e.target.files?.[0] || null,
                                  )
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
                                  handleUpload(
                                    doc.id,
                                    e.target.files?.[0] || null,
                                  )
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
                </div>
              )}
            </div>
          );
        })}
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
