import axios from "axios";
import type {
  Loan,
  EmiScheduleItem,
  PaymentHistory,
  RazorpayOrderResponse,
  ApiResponse,
} from "../types/repayments";

const API_BASE_URL ="http://localhost:8081/api";

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

// Add auth token to requests
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem("authToken");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const repaymentApi = {
  // Get all loans for a user
  getUserLoans: async (): Promise<Loan[]> => {
    const response = await apiClient.get<ApiResponse<Loan[]>>("/loans");
    return response.data.data || [];
  },

  // Get loan by ID
  getLoanById: async (loanId: string): Promise<Loan> => {
    const response = await apiClient.get<ApiResponse<Loan>>(`/loans/${loanId}`);
    return response.data.data!;
  },

  // Get EMI schedule for a loan
  getEmiSchedule: async (loanId: string): Promise<EmiScheduleItem[]> => {
    const response = await apiClient.get<ApiResponse<EmiScheduleItem[]>>(
      `/repayments/schedule/${loanId}`,
    );
    return response.data.data || [];
  },

  // Get payment history for a loan
  getPaymentHistory: async (loanId: string): Promise<PaymentHistory[]> => {
    const response = await apiClient.get<ApiResponse<PaymentHistory[]>>(
      `/repayments/history/${loanId}`,
    );
    return response.data.data || [];
  },

  // Create Razorpay order
  createPaymentOrder: async (
    loanId: string,
    amount: number,
  ): Promise<RazorpayOrderResponse> => {
    const response = await apiClient.post<ApiResponse<RazorpayOrderResponse>>(
      "/payments/create-order",
      { loanId, amount },
    );
    return response.data.data!;
  },

  // Verify payment
  verifyPayment: async (paymentData: {
    razorpay_order_id: string;
    razorpay_payment_id: string;
    razorpay_signature: string;
    loanId: string;
    amount: number;
  }): Promise<PaymentHistory> => {
    const response = await apiClient.post<ApiResponse<PaymentHistory>>(
      "/payments/verify-payment",
      paymentData,
    );
    return response.data.data!;
  },

  // Download receipt
  downloadReceipt: async (paymentId: string): Promise<Blob> => {
    const response = await apiClient.get(`/payments/receipt/${paymentId}`, {
      responseType: "blob",
    });
    return response.data;
  },
};
export { Loan,apiClient };
