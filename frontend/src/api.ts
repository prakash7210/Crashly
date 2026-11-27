const API = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'
export type Transaction = { id:number; kind:'income'|'expense'; amount:number; category:string; description:string; date:string }
export type Dashboard = { income:number; expenses:number; balance:number; recent:Transaction[]; categories:{name:string;amount:number}[] }
export const getToken = () => localStorage.getItem('cashly_token') || ''
export const call = async <T,>(path:string, options:RequestInit = {}):Promise<T> => {
  const headers:Record<string,string> = {'Content-Type':'application/json', ...(options.headers as Record<string,string> || {})}
  if (getToken()) headers.Authorization = `Bearer ${getToken()}`
  const response = await fetch(API + path, {...options, headers})
  if (!response.ok) { const body = await response.json().catch(()=>null); throw new Error(body?.detail || 'Something went wrong. Please try again.') }
  if (response.status === 204) return undefined as T
  return response.json()
}
export const currency = (value:number) => new Intl.NumberFormat('en-IN', {style:'currency', currency:'INR', maximumFractionDigits:0}).format(value)
