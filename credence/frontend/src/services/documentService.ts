import api from "./api";

// Document type mapping (must match backend)
export const DOC_TYPE_MAP: { [key: string]: string } = {
  // KYC Documents
  "1": "AADHAAR",
  "2": "PAN",
  "3": "BANK_STATEMENT",
  "4": "SALARY_SLIP",
  "5": "PASSPORT_PHOTO",

  // Education Loan
  "7": "EDUCATION_CERTIFICATE",

  // Home Loan
  "8": "SALE_AGREEMENT",

  // Consumer Durable Loan
  "9": "PRODUCT_QUOTATION",
};

// Reverse mapping for backend to frontend
export const REVERSE_DOC_MAP: { [key: string]: string } = {
  AADHAAR: "1",
  PAN: "2",
  BANK_STATEMENT: "3",
  SALARY_SLIP: "4",
  PASSPORT_PHOTO: "5",
  EDUCATION_CERTIFICATE: "7",
  SALE_AGREEMENT: "8",
  PRODUCT_QUOTATION: "9",
};

// Get all documents
export const getAllDocuments = async (userId: string, loanId: string) => {
  const response = await api.get("/api/documents/", {
    params: { userId, loanId },
  });
  return response.data;
};

// Get single document
export const getDocument = async (
  userId: string,
  loanId: string,
  docType: string,
) => {
  const response = await api.get(`/api/documents/${docType}`, {
    params: { userId, loanId },
  });
  return response.data;
};

// Upload document
export const uploadDocument = async (
  userId: string,
  loanId: string,
  docType: string,
  file: File,
) => {
  const formData = new FormData();
  formData.append("file", file);

  const response = await api.post(
    `/api/documents/${docType}/upload`,
    formData,
    {
      params: { userId, loanId },
      headers: {
        "Content-Type": "multipart/form-data",
      },
    },
  );
  return response.data;
};

// Delete document
export const deleteDocument = async (
  userId: string,
  loanId: string,
  docType: string,
) => {
  const response = await api.delete(`/api/documents/${docType}`, {
    params: { userId, loanId },
  });
  return response.data;
};

// Verify document (Admin only)
export const verifyDocument = async (
  userId: string,
  loanId: string,
  docType: string,
) => {
  const response = await api.put(`/api/documents/${docType}/verify`, null, {
    params: { userId, loanId },
  });
  return response.data;
};

// Reject document (Admin only)
export const rejectDocument = async (
  userId: string,
  loanId: string,
  docType: string,
  remarks?: string,
) => {
  const response = await api.put(`/api/documents/${docType}/reject`, null, {
    params: { userId, loanId, remarks },
  });
  return response.data;
};

// Get documents by category
export const getDocumentsByCategory = async (
  userId: string,
  loanId: string,
  category: "kyc" | "education" | "home" | "consumer",
) => {
  const allDocs = await getAllDocuments(userId, loanId);

  const categoryMap = {
    kyc: ["AADHAAR", "PAN", "BANK_STATEMENT", "SALARY_SLIP", "PASSPORT_PHOTO"],
    education: ["EDUCATION_CERTIFICATE"],
    home: ["SALE_AGREEMENT"],
    consumer: ["PRODUCT_QUOTATION"],
  };

  return {
    ...allDocs,
    documents: allDocs.documents.filter((doc: any) =>
      categoryMap[category].includes(doc.documentType),
    ),
  };
};

// Check KYC completion status
export const checkKYCCompletion = async (userId: string, loanId: string) => {
  const response = await getAllDocuments(userId, loanId);

  const kycDocTypes = [
    "AADHAAR",
    "PAN",
    "BANK_STATEMENT",
    "SALARY_SLIP",
    "PASSPORT_PHOTO",
  ];
  const kycDocs = response.documents.filter((doc: any) =>
    kycDocTypes.includes(doc.documentType),
  );

  const verifiedCount = kycDocs.filter(
    (doc: any) => doc.status === "VERIFIED",
  ).length;

  return {
    total: kycDocTypes.length,
    verified: verifiedCount,
    percentage: Math.round((verifiedCount / kycDocTypes.length) * 100),
    isComplete: verifiedCount === kycDocTypes.length,
  };
};

// Get loan eligibility
export const getLoanEligibility = async (userId: string, loanId: string) => {
  const kycStatus = await checkKYCCompletion(userId, loanId);
  const allDocs = await getAllDocuments(userId, loanId);

  const hasEducationDoc = allDocs.documents.some(
    (doc: any) =>
      doc.documentType === "EDUCATION_CERTIFICATE" && doc.status === "VERIFIED",
  );

  const hasHomeDoc = allDocs.documents.some(
    (doc: any) =>
      doc.documentType === "SALE_AGREEMENT" && doc.status === "VERIFIED",
  );

  const hasConsumerDoc = allDocs.documents.some(
    (doc: any) =>
      doc.documentType === "PRODUCT_QUOTATION" && doc.status === "VERIFIED",
  );

  return {
    personalLoan: kycStatus.isComplete,
    educationLoan: kycStatus.isComplete && hasEducationDoc,
    homeLoan: kycStatus.isComplete && hasHomeDoc,
    consumerLoan: kycStatus.isComplete && hasConsumerDoc,
    kycProgress: kycStatus.percentage,
  };
};
