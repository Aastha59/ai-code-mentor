import { Bar } from "react-chartjs-2";
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title } from "chart.js";

ChartJS.register(CategoryScale, LinearScale, BarElement, Title);

export default function ScoreChart({ breakdown }) {
  const labels = Object.keys(breakdown);
  const data = {
    labels,
    datasets: [
      {
        label: "Score (0-10)",
        data: Object.values(breakdown),
        backgroundColor: ["#4cafef"],
      },
    ],
  };
  return <Bar data={data} />;
}
