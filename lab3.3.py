import numpy as np
import matplotlib.pyplot as plt
from scipy import interpolate, optimize, integrate


def generate_sensor_data(seed=42):
    """
    Генерирует показания датчика температуры за сутки (0..23 ч.) со случайными пропусками.
    """
    np.random.seed(seed)

    hours = np.arange(24, dtype=float)

    temps = 25.0 - 0.08 * (hours - 14)**2 + np.random.uniform(-0.5, 0.5, 24)

    keep_mask = np.random.rand(24) > 0.35

    keep_mask[0] = True
    keep_mask[-1] = True

    return hours[keep_mask], temps[keep_mask]


def format_time(hours_float):
    """
    Переводит дробные часы (например, 14.5) в привычный формат "ЧЧ:ММ" ("14:30").
    """
    h = int(hours_float)
    m = int(round((hours_float - h) * 60))
    if m == 60:
        h += 1
        m = 0
    return f"{h:02d}:{m:02d}"


def main():
    hours_raw, temps_raw = generate_sensor_data(seed=10)
    print(f"Получено {len(hours_raw)} записей из 24 возможных.")

    temp_func = interpolate.CubicSpline(hours_raw, temps_raw)

    all_hours = np.arange(24)
    restored_temps = temp_func(all_hours)

    print("\n--- Восстановленная температура по часам ---")
    for h, t in zip(all_hours, restored_temps):
        status = "(замер)" if h in hours_raw else "(восстановлено)"
        print(f"{h:02d}:00 -> {t:.2f} °C {status}")

    res_min = optimize.minimize_scalar(temp_func, bounds=(0, 23), method='bounded')
    t_min_time = res_min.x
    t_min_val = res_min.fun

    res_max = optimize.minimize_scalar(lambda t: -temp_func(t), bounds=(0, 23), method='bounded')
    t_max_time = res_max.x
    t_max_val = -res_max.fun

    print(f"\nМинимальная температура: {t_min_val:.2f} °C в {format_time(t_min_time)}")
    print(f"Максимальная температура: {t_max_val:.2f} °C в {format_time(t_max_time)}")

    integral_val, _ = integrate.quad(temp_func, 0, 23)
    avg_temp = integral_val / 23
    print(f"Среднесуточная температура: {avg_temp:.2f} °C")

    target_temp = 22.0
    diff_func = lambda t: temp_func(t) - target_temp

    crossing_times = []
    for start, end in [(0, t_max_time), (t_max_time, 23)]:
        if diff_func(start) * diff_func(end) <= 0:
            root_res = optimize.root_scalar(diff_func, bracket=[start, end], method='brentq')
            crossing_times.append(root_res.root)

    print(f"\nПересечения порога {target_temp} °C:")
    for ct in crossing_times:
        print(f" -> в {format_time(ct)} (точное значение: {ct:.3f} ч.)")

    plt.figure(figsize=(11, 6))

    t_smooth = np.linspace(0, 23, 500)
    plt.plot(t_smooth, temp_func(t_smooth), label='Восстановленная кривая (CubicSpline)', color='#1f77b4', linewidth=2)

    plt.scatter(hours_raw, temps_raw, color='black', zorder=5, label='Исходные данные датчика')

    plt.scatter([t_min_time], [t_min_val], color='blue', s=100, zorder=6,
                label=f'Минимум: {t_min_val:.1f}°C ({format_time(t_min_time)})')
    plt.scatter([t_max_time], [t_max_val], color='red', s=100, zorder=6,
                label=f'Максимум: {t_max_val:.1f}°C ({format_time(t_max_time)})')

    plt.axhline(target_temp, color='green', linestyle='--', linewidth=1.5, label=f'Граница нормы ({target_temp}°C)')

    if crossing_times:
        plt.scatter(crossing_times, [target_temp] * len(crossing_times), color='green', marker='x', s=90,
                    linewidths=2.5, zorder=7, label='Пересечение нормы')

    plt.title('Аналитика температурного режима в теплице за сутки', fontsize=14, pad=12)
    plt.xlabel('Время суток (часы)', fontsize=11)
    plt.ylabel('Температура воздуха (°C)', fontsize=11)
    plt.xticks(np.arange(0, 24, 1))
    plt.grid(True, linestyle=':', alpha=0.7)
    plt.legend(loc='upper left', frameon=True)
    plt.tight_layout()

    plt.show()


if __name__ == "__main__":
    main()
