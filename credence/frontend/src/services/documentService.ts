import api from "./api";

// Document type mapping (must match backend)
export const DOC_TYPE_MAP: { [key: string]: string } = {
  "1": "AADHAAR",
  "2": "PAN",
  "3": "BANK_STATEMENT",
  "4": "SALARY_SLIP",
  "5": "PASSPORT_PHOTO",
  "6": "ADDRESS_PROOF",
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
