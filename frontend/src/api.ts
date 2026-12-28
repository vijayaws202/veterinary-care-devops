export type Owner={id:number;name:string;email:string;phone:string|null};
export type Pet={id:number;name:string;species:string;breed:string|null;age:number|null;owner_id:number};
export type Vet={id:number;name:string;specialization:string|null};
export type Appointment={id:number;pet_id:number;veterinarian_id:number;appointment_date:string;reason:string;status:string};
export type MedicalRecord={id:number;pet_id:number;appointment_id:number|null;diagnosis:string;treatment:string;prescription:string|null;created_at:string};
export async function api<T>(path:string,options?:RequestInit):Promise<T>{
 const res=await fetch(path,options);
 if(!res.ok){let detail=`HTTP ${res.status}`;try{const body=await res.json();detail=typeof body.detail==='string'?body.detail:JSON.stringify(body.detail??body)}catch{}throw new Error(detail)}
 return res.json() as Promise<T>;
}
export function post<T>(path:string,data:unknown){return api<T>(path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});}
export function put<T>(path:string,data:unknown){return api<T>(path,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});}
export function patch<T>(path:string){return api<T>(path,{method:'PATCH'});}
