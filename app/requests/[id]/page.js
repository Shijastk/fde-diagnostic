import { requests } from "@/data/requests";
export default async function RequestDetailPage({ params }) {
 const { id } = await params;
 const request = requests.find((r) => r.id === id);
 return (
 <main className="p-8">
 <h1 className="text-2xl font-bold">{request.title}</h1>
 <p>Status: {request.status}</p>
 <p>Priority: {request.priority}</p>
 <p className="mt-4">{request.description}</p>
 </main>
 );
}