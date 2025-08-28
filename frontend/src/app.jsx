// import React, { useEffect, useState } from "react";
// import PassengerTable from "./components/PassengerTable";
// import InvoiceTable from "./components/InvoiceTable";

// export default function App() {
//   const [passengers, setPassengers] = useState([]);
//   const [invoices, setInvoices] = useState([]);

//   useEffect(() => {
//     fetch("http://localhost:8000/passengers")
//       .then(res => res.json())
//       .then(setPassengers);
//     fetch("http://localhost:8000/invoices")
//       .then(res => res.json())
//       .then(setInvoices);
//   }, []);

//   return (
//     <div className="p-6">
//       <h1 className="text-xl font-bold mb-4">Invoice Dashboard</h1>
//       <PassengerTable passengers={passengers} />
//       <InvoiceTable invoices={invoices} />
//     </div>
//   );
// }

import React from "react";
import PassengerTable from "./components/PassengerTable";
import InvoiceTable from "./components/InvoiceTable";

export default function App() {
  return (
    <div className="p-6 bg-gray-100 min-h-screen">
      <h1 className="text-3xl font-bold mb-6">Invoice Dashboard</h1>
      <PassengerTable />
      <InvoiceTable />
    </div>
  );
}
