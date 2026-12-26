// One place that decides the label and color of every status.
const STATUS = {
  CONFIRMEE:  { label: "Confirmée",       style: "bg-emerald-100 text-emerald-800" },
  ATTENTE:    { label: "En attente",      style: "bg-amber-100 text-amber-800" },
  EN_ATTENTE: { label: "En attente",      style: "bg-amber-100 text-amber-800" },
  ANNULEE:    { label: "Annulée",         style: "bg-slate-200 text-slate-600" },
  OUVERT:     { label: "Ouvert",          style: "bg-ocean-100 text-ocean-800" },
  OCCUPER:    { label: "Occupé",          style: "bg-amber-100 text-amber-800" },
  FERMEE:     { label: "Inscriptions closes", style: "bg-slate-200 text-slate-600" },
};

export default function Badge({ status }) {
  const { label, style } = STATUS[status] ?? { label: status, style: "bg-slate-100 text-slate-700" };
  return <span className={`rounded-full px-3 py-1 text-sm font-medium ${style}`}>{label}</span>;
}
