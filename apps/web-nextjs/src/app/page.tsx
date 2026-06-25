import { componentStatuses, statusLabel } from "@/lib/implementation-status";

export default function StatusPage() {
  return (
    <main>
      <h1>TenderSignal</h1>
      <p>
        Human-governed AI qualification accelerator for Australian government
        suppliers — not a win predictor. This page reflects what is actually
        implemented today, not the target architecture.
      </p>

      <h2>Implementation status</h2>
      <table>
        <thead>
          <tr>
            <th scope="col">Component</th>
            <th scope="col">Status</th>
            <th scope="col">Note</th>
          </tr>
        </thead>
        <tbody>
          {componentStatuses.map((entry) => (
            <tr key={entry.name}>
              <td>{entry.name}</td>
              <td>{statusLabel[entry.status]}</td>
              <td>{entry.note}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </main>
  );
}
