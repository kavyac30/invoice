// import React from "react";

// export default function PassengerTable({ passengers }) {
//   const handleDownload = async (id) => {
//     await fetch(`http://localhost:8000/download/${id}`, { method: "POST" });
//     window.location.reload();
//   };
//   const handleParse = async (id) => {
//     await fetch(`http://localhost:8000/parse/${id}`, { method: "POST" });
//     window.location.reload();
//   };

//   return (
//     <table className="table-auto border w-full mb-6">
//       <thead>
//         <tr className="bg-gray-200">
//           <th>ID</th><th>Name</th><th>Invoice ID</th>
//           <th>Download Status</th><th>Parse Status</th><th>Actions</th>
//         </tr>
//       </thead>
//       <tbody>
//         {passengers.map(p => (
//           <tr key={p.id} className="border-b">
//             <td>{p.id}</td>
//             <td>{p.name}</td>
//             <td>{p.invoice_id}</td>
//             <td>{p.download_status}</td>
//             <td>{p.parse_status}</td>
//             <td>
//               <button onClick={() => handleDownload(p.id)} className="px-2 py-1 bg-blue-500 text-white rounded mr-2">
//                 Download
//               </button>
//               <button onClick={() => handleParse(p.id)} disabled={p.download_status !== "Success"} className="px-2 py-1 bg-green-500 text-white rounded">
//                 Parse
//               </button>
//             </td>
//           </tr>
//         ))}
//       </tbody>
//     </table>
//   );
// }


import React, { useEffect, useState } from "react";
import axios from "axios";

export default function PassengerTable() {
  const [passengers, setPassengers] = useState([]);

  useEffect(() => {
    axios.get("http://localhost:8000/passengers")
      .then(res => setPassengers(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div className="mb-8">
      <h2 className="text-2xl font-semibold mb-4">Passengers</h2>
      <table className="w-full table-auto bg-white shadow-md rounded">
        <thead>
          <tr className="bg-gray-200">
            <th className="p-2">Name</th>
            <th className="p-2">Download Status</th>
            <th className="p-2">Parse Status</th>
          </tr>
        </thead>
        <tbody>
          {passengers.length === 0 ? (
            <tr><td colSpan="3" className="text-center p-4">No data found</td></tr>
          ) : (
            passengers.map(p => (
              <tr key={p.id} className="border-b">
                <td className="p-2">{p.name}</td>
                <td className="p-2">{p.download_status}</td>
                <td className="p-2">{p.parse_status}</td>
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  );
}
