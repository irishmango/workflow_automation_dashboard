import React from "react";

export interface Automation {
    id: number;
    name: string;
    trigger: string;
    schedule_cron?: string | null;
    enabled: boolean;
}

type Props = {
    automations: Automation[];
    onRun?: (id: number) => void;
    onToggle?: (id: number, next: boolean) => void;
};

const AutomationTable: React.FC<Props> = ({ automations, onRun, onToggle }) => {
    if (!automations.length) {
        return <div className="card"><div className="card__body empty">No automations yet.</div></div>;
    }

    return (
        <div className="card">
            <div className="card__body">
                <table className="table">
                    <thead>
                        <tr>
                            <th>Name</th>
                            <th>Trigger</th>
                            <th>Schedule (cron)</th>
                            <th>Status</th>
                            <th style={{ textAlign: "right" }}>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {automations.map(a => (
                            <tr key={a.id}>
                                <td>{a.name}</td>
                                <td>{a.trigger}</td>
                                <td>{a.schedule_cron ? <span className="code">{a.schedule_cron}</span> : "—"}</td>
                                <td>
                                    <span className={`badge ${a.enabled ? "badge--on" : "badge--off"}`}>
                                        {a.enabled ? "Enabled" : "Disabled"}
                                    </span>
                                </td>
                                <td>
                                    <div className="actions">
                                        <button className="btn btn--ghost" onClick={() => onRun?.(a.id)}>Run</button>
                                        <button
                                            className={`btn ${a.enabled ? "btn--danger" : "btn--primary"}`}
                                            onClick={() => onToggle?.(a.id, !a.enabled)}
                                        >
                                            {a.enabled ? "Disable" : "Enable"}
                                        </button>
                                    </div>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default AutomationTable;