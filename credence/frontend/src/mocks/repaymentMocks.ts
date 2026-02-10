import MockAdapter from "axios-mock-adapter";
import {apiClient} from "../services/repaymentsApi";

const mock = new MockAdapter(apiClient, { delayResponse: 500 });

mock.onGet("/loans").reply(200, {
  data: [
    {
      id: "loan_1",
      loanAmount: 500000,
      interestRate: 10,
      tenureMonths: 24,
      status: "ACTIVE",
    },
  ],
});

mock.onGet(/\/repayments\/schedule\/.*/).reply(200, {
  data: [
    {
      id: "emi_1",
      month: 1,
      dueDate: "2025-03-10",
      emiAmount: 23000,
      principal: 20000,
      interest: 3000,
      status: "pending",
    },
  ],
});


mock.onGet(/\/repayments\/history\/.*/).reply(200, {
  data: [
    {
      id: "pay_1",
      paymentDate: "2025-02-15",
      amount: 23000,
      paymentMethod: "UPI",
      status: "success",
    },
  ],
});


mock.onGet(/\/loans\/.*/).reply(200, {
  data: {
    id: "loan_1",
    loanNumber: "LN-001",
    loanType: "Personal Loan",
    loanAmount: 500000,
    outstandingAmount: 230000,
    interestRate: 10,
    tenureMonths: 24,
    status: "ACTIVE",
  },
});

mock.onGet(/\/loans\/.*/).reply(200, {
  data: {
    id: "loan_1",
    loanNumber: "LN-001",
    loanType: "Personal Loan",
    principalAmount: 500000,
    emiAmount: 23000,
    remainingEmis: 10,
    outstandingAmount: 230000,
    interestRate: 10,
    tenureMonths: 24,
    status: "ACTIVE",
  },
});
