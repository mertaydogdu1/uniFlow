import { useState } from "react";
import { mockTasks } from "../mocks/data";

function formatDate(isoDate: string | null) {
  if (!isoDate) return "Tarih yok";
  return new Date(isoDate).toLocaleDateString("tr-TR", { day: "numeric", month: "long", year: "numeric" });
}

export default function TasksPage() {
  // Prototip: görev durumu yalnızca tarayıcıda tutulur. Kalıcı takip madde 7'de eklenecek.
  const [tasks, setTasks] = useState(mockTasks);

  const doneCount = tasks.filter((task) => task.done).length;
  const percent = tasks.length === 0 ? 0 : Math.round((doneCount / tasks.length) * 100);

  function toggle(id: number) {
    setTasks((current) => current.map((task) => (task.id === id ? { ...task, done: !task.done } : task)));
  }

  return (
    <div className="page">
      <p className="eyebrow">Görev takibi · Örnek Vakfı 2027 Lisans Bursu</p>
      <h1>Başvuru görevlerin</h1>

      <div className="progress">
        <div className="progress-bar" style={{ width: `${percent}%` }} />
      </div>
      <p className="muted">
        {doneCount} / {tasks.length} görev tamamlandı (%{percent})
      </p>

      <ul className="tasks">
        {tasks.map((task) => (
          <li key={task.id} className={task.done ? "task done" : "task"}>
            <label>
              <input type="checkbox" checked={task.done} onChange={() => toggle(task.id)} />
              <span className="task-title">{task.title}</span>
            </label>
            <span className="task-meta">
              Son gün: {formatDate(task.due_date)}
              {task.kaynak_sayfa !== null && ` · Kaynak: sayfa ${task.kaynak_sayfa}`}
            </span>
          </li>
        ))}
      </ul>

      <div className="callout">
        Başvuruyu göndermek senin sorumluluğunda. Tüm görevler tamamlansa bile başvurunun kabul edileceği garanti
        değildir.
      </div>
    </div>
  );
}
