const STYLES = {
  success: "bg-emerald-50 border-emerald-200 text-emerald-800",
  info:    "bg-ocean-100 border-ocean-200 text-ocean-800",
  error:   "bg-red-50 border-red-200 text-red-800",
};

// message = { type: "success" | "info" | "error", text: "..." } or null
export default function Message({ message }) {
  if (!message) return null;
  return (
    <p role="status" className={`mb-4 rounded-lg border px-4 py-3 ${STYLES[message.type]}`}>
      {message.text}
    </p>
  );
}
