import MockAdapter from "axios-mock-adapter";
import api from "../services/api";
import {
  getAllDocuments,
  getDocument,
  uploadDocument,
  deleteDocument,
  verifyDocument,
  rejectDocument,
} from "../services/documentService";
import { describe, test, expect } from "@jest/globals";

const mock = new MockAdapter(api);

const USER_ID = "test_user_1";
const LOAN_ID = "test_loan_1";
const DOC_TYPE = "AADHAAR";

afterEach(() => {
  mock.reset();
});

describe("Document API Service Tests", () => {
  test("getAllDocuments - success", async () => {
    mock.onGet("/api/documents/").reply(200, {
      success: true,
      documents: [],
    });

    const response = await getAllDocuments(USER_ID, LOAN_ID);

    expect(response.success).toBe(true);
    expect(Array.isArray(response.documents)).toBe(true);
  });

  test("getDocument - success", async () => {
    mock.onGet(`/api/documents/${DOC_TYPE}`).reply(200, {
      success: true,
      document: { documentType: DOC_TYPE },
    });

    const response = await getDocument(USER_ID, LOAN_ID, DOC_TYPE);

    expect(response.success).toBe(true);
    expect(response.document.documentType).toBe(DOC_TYPE);
  });

  test("uploadDocument - success", async () => {
    // 👇 File mock (IMPORTANT)
    const file = new Blob(["dummy pdf content"], {
      type: "application/pdf",
    }) as File;

    mock.onPost(`/api/documents/${DOC_TYPE}/upload`).reply(201, {
      success: true,
      document: {
        documentType: DOC_TYPE,
        status: "UNDER_REVIEW",
      },
    });

    const response = await uploadDocument(USER_ID, LOAN_ID, DOC_TYPE, file);

    expect(response.success).toBe(true);
    expect(response.document.status).toBe("UNDER_REVIEW");
  });

  test("deleteDocument - success", async () => {
    mock.onDelete(`/api/documents/${DOC_TYPE}`).reply(200, {
      success: true,
      message: "Document deleted",
    });

    const response = await deleteDocument(USER_ID, LOAN_ID, DOC_TYPE);

    expect(response.success).toBe(true);
  });

  test("verifyDocument - success", async () => {
    mock.onPut(`/api/documents/${DOC_TYPE}/verify`).reply(200, {
      success: true,
      status: "VERIFIED",
    });

    const response = await verifyDocument(USER_ID, LOAN_ID, DOC_TYPE);

    expect(response.success).toBe(true);
    expect(response.status).toBe("VERIFIED");
  });

  test("rejectDocument - success", async () => {
    mock.onPut(`/api/documents/${DOC_TYPE}/reject`).reply(200, {
      success: true,
      status: "REJECTED",
    });

    const response = await rejectDocument(
      USER_ID,
      LOAN_ID,
      DOC_TYPE,
      "Blurred image",
    );

    expect(response.success).toBe(true);
    expect(response.status).toBe("REJECTED");
  });
});
