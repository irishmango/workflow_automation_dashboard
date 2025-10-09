import React, { useEffect, useState } from "react";
import api from "../api";
import AutomationTable, { type Automation } from "../components/AutomationTable";
const Dashboard: React.FC = () => {
    const [automations, setAutomations] = useState<Automation[]>([]);

    const load = () =>
        api.get<Automation[]>("/automations/")
            .then(res => {
                console.log("automations from API:", res.data);
                setAutomations(res.data);
            })
            .catch(err => {
                console.error("GET /automations/ failed", err);
            });

    useEffect(() => { load().catch(console.error); }, []);

    // You can wire these later; for now they’re just placeholders.
    const handleRun = async (id: number) => {
        try { await api.post(`/automations/${id}/run`); } catch (e) { console.error(e); }
    };

    const handleToggle = async (id: number, next: boolean) => {
        try {
            await api.patch(`/automations/${id}`, { enabled: next });
            await load();
        } catch (e) { console.error(e); }
    };

    return (
        <div className="container">
            <div className="header">
                <div>
                    <div className="title">⚙️ Workflow Automation Dashboard</div>
                    <div className="subtitle">Manage schedules and run jobs</div>
                </div>
            </div>

            <AutomationTable
                automations={automations}
                onRun={handleRun}
                onToggle={handleToggle}
            />
        </div>
    );
};

export default Dashboard;