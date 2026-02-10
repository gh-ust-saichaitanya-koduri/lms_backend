// Loan Types
export interface Loan {
  id: string;
  loanNumber: string;
  loanType: string;
  principalAmount: number;
  outstandingAmount: number;
  emiAmount: number;
  interestRate: number;
  tenure: number;
  remainingEmis: number;
  startDate: string;
  endDate: string;
  status: "active" | "closed" | "defaulted";
}

// EMI Schedule Types
export interface EmiScheduleItem {
  id: string;
  loanId: string;
  installmentNumber: number;
  month: string;
  dueDate: string;
  emiAmount: number;
  principalAmount: number;
  interestAmount: number;
  status: "paid" | "pending" | "upcoming" | "overdue";
  paidDate?: string;
  paidAmount?: number;
  lateFee?: number;
}

// Payment History Types
export interface PaymentHistory {
  id: string;
  loanId: string;
  transactionId: string;
  razorpayOrderId: string;
  razorpayPaymentId: string;
  paymentDate: string;
  amount: number;
  paymentMethod: string;
  status: "success" | "failed" | "pending";
  receiptUrl?: string;
}

// Razorpay Types
export interface RazorpayOrderResponse {
  orderId: string;
  amount: number;
  currency: string;
  key: string;
}

export interface RazorpaySuccessResponse {
  razorpay_payment_id: string;
  razorpay_order_id: string;
  razorpay_signature: string;
}

// API Response Types
export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  message?: string;
  error?: string;
}
