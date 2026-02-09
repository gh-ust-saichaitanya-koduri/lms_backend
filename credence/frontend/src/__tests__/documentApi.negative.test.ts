import { describe, test, expect } from "@jest/globals";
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

const mock = new MockAdapter(api);

const USER_ID = "test_user_1";
const LOAN_ID = "test_loan_1";
const DOC_TYPE = "AADHAAR";

afterEach(() => {
  mock.reset();
});

describe("Document API – Negative Test Cases", () => {
  test("getAllDocuments - 500 Internal Server Error", async () => {
    mock.onGet("/api/documents/").reply(500);

    await expect(getAllDocuments(USER_ID, LOAN_ID)).rejects.toThrow();
  });

  test("getDocument - 404 Not Found", async () => {
    mock.onGet(`/api/documents/${DOC_TYPE}`).reply(404);

    await expect(getDocument(USER_ID, LOAN_ID, DOC_TYPE)).rejects.toThrow();
  });

  test("uploadDocument - 400 Bad Request", async () => {
    const file = new Blob(["dummy"], {
      type: "application/pdf",
    }) as File;

    mock.onPost(`/api/documents/${DOC_TYPE}/upload`).reply(400, {
      message: "Invalid document",
    });

    await expect(
      uploadDocument(USER_ID, LOAN_ID, DOC_TYPE, file),
    ).rejects.toThrow();
  });

  test("deleteDocument - 401 Unauthorized", async () => {
    mock.onDelete(`/api/documents/${DOC_TYPE}`).reply(401);

    await expect(deleteDocument(USER_ID, LOAN_ID, DOC_TYPE)).rejects.toThrow();
  });

  test("verifyDocument - 403 Forbidden", async () => {
    mock.onPut(`/api/documents/${DOC_TYPE}/verify`).reply(403);

    await expect(verifyDocument(USER_ID, LOAN_ID, DOC_TYPE)).rejects.toThrow();
  });

  test("rejectDocument - 400 Bad Request", async () => {
    mock.onPut(`/api/documents/${DOC_TYPE}/reject`).reply(400, {
      message: "Remarks required",
    });

    await expect(rejectDocument(USER_ID, LOAN_ID, DOC_TYPE)).rejects.toThrow();
  });
});
