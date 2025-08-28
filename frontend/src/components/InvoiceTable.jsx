// import React from "react";

// export default function InvoiceTable({ invoices }) {
//   return (
//     <table className="table-auto border w-full">
//       <thead>
//         <tr className="bg-gray-200">
//           <th>Invoice No</th><th>Date</th><th>Airline</th>
//           <th>Amount</th><th>GSTIN</th><th>File</th>
//         </tr>
//       </thead>
//       <tbody>
//         {invoices.map(inv => (
//           <tr key={inv.id} className="border-b">
//             <td>{inv.invoice_no}</td>
//             <td>{inv.date}</td>
//             <td>{inv.airline}</td>
//             <td>{inv.amount}</td>
//             <td>{inv.gstin}</td>
//             <td><a href={`/${inv.raw_file}`} target="_blank" rel="noreferrer">Open PDF</a></td>
//           </tr>
//         ))}
//       </tbody>
//     </table>
//   );
// }


import React, { useEffect, useState } from "react";
import axios from "axios";

export default function InvoiceTable() {
  const [invoices, setInvoices] = useState([]);

  useEffect(() => {
    axios.get("http://localhost:8000/invoices")
      .then(res => setInvoices(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Invoices</h2>
      <table className="w-full table-auto bg-white shadow-md rounded">
        <thead>
          <tr className="bg-gray-200">
            <th className="p-2">Invoice No</th>
            <th className="p-2">Date</th>
            <th className="p-2">Airline</th>
            <th className="p-2">Amount</th>
            <th className="p-2">GSTIN</th>
            <th className="p-2">PDF</th>
          </tr>
        </thead>
        <tbody>
          {invoices.length === 0 ? (
            <tr><td colSpan="6" className="text-center p-4">No invoices found</td></tr>
          ) : (
            invoices.map(inv => (
              <tr key={inv.id} className="border-b">
                <td className="p-2">{inv.invoice_no}</td>
                <td className="p-2">{inv.date}</td>
                <td className="p-2">{inv.airline}</td>
                <td className="p-2">{inv.amount}</td>
                <td className="p-2">{inv.gstin}</td>
                <td className="p-2">
                  <a
                    className="text-blue-500 hover:underline"
                    href={`http://localhost:8000/invoices/${inv.raw_file}`}
                    target="_blank"
                  >
                    View PDF
                  </a>
                </td>
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  );
}
