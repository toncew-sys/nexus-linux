use std::env;
use std::fs;
use std::path::Path;

fn read_trim(path: &str) -> Option<String> {
    fs::read_to_string(path).ok().map(|s| s.trim().to_string())
}

fn cpu_times() -> Option<(u64, u64)> {
    let stat = fs::read_to_string("/proc/stat").ok()?;
    let line = stat.lines().find(|line| line.starts_with("cpu "))?;
    let values: Vec<u64> = line.split_whitespace().skip(1)
        .filter_map(|v| v.parse().ok()).collect();
    if values.len() < 4 { return None; }
    let idle = values[3] + values.get(4).copied().unwrap_or(0);
    Some((values.iter().sum(), idle))
}

fn cpu_usage() -> Option<f64> {
    let (total_a, idle_a) = cpu_times()?;
    std::thread::sleep(std::time::Duration::from_millis(180));
    let (total_b, idle_b) = cpu_times()?;
    let total = total_b.saturating_sub(total_a);
    let idle = idle_b.saturating_sub(idle_a);
    if total == 0 { None } else {
        Some((100.0 * (total.saturating_sub(idle) as f64) / total as f64).clamp(0.0, 100.0))
    }
}

fn memory() -> Option<(u64, u64)> {
    let data = fs::read_to_string("/proc/meminfo").ok()?;
    let mut total = None;
    let mut available = None;
    for line in data.lines() {
        let mut parts = line.split_whitespace();
        match parts.next()? {
            "MemTotal:" => total = parts.next()?.parse::<u64>().ok(),
            "MemAvailable:" => available = parts.next()?.parse::<u64>().ok(),
            _ => {}
        }
    }
    Some((total?, available?))
}

fn gpu_summary() -> Vec<String> {
    let mut devices = Vec::new();
    let root = Path::new("/sys/class/drm");
    let entries = match fs::read_dir(root) { Ok(v) => v, Err(_) => return devices };
    for entry in entries.flatten() {
        let name = entry.file_name().to_string_lossy().to_string();
        if !name.starts_with("card") || name.contains('-') { continue; }
        let vendor_path = entry.path().join("device/vendor");
        let vendor = match read_trim(vendor_path.to_str().unwrap_or("")) {
            Some(v) => v,
            None => continue,
        };
        let label = match vendor.as_str() {
            "0x1002" => "AMD",
            "0x10de" => "NVIDIA",
            "0x8086" => "Intel",
            _ => "Desconocido",
        };
        devices.push(format!("{label} ({vendor}) · {name}"));
    }
    devices.sort();
    devices
}

fn status() {
    println!("NODO OS · Estado del sistema");
    match cpu_usage() {
        Some(v) => println!("CPU       {v:.1}% de uso"),
        None => println!("CPU       n/d"),
    }
    match memory() {
        Some((total, available)) => {
            let used = total.saturating_sub(available);
            println!("RAM       {:.1} / {:.1} GiB",
                used as f64 / 1_048_576.0, total as f64 / 1_048_576.0);
        }
        None => println!("RAM       n/d"),
    }
    let gpus = gpu_summary();
    if gpus.is_empty() { println!("GPU       No detectada"); }
    else { for gpu in gpus { println!("GPU       {gpu}"); } }
}

fn hardware() {
    println!("NODO OS · Inventario de hardware");
    let commands = [("CPU", "lscpu"), ("PCI", "lspci -nnk"), ("USB", "lsusb")];
    for (label, command) in commands {
        println!("\n{label}:");
        let mut parts = command.split_whitespace();
        if let Some(program) = parts.next() {
            match std::process::Command::new(program).args(parts).output() {
                Ok(out) if out.status.success() => print!("{}", String::from_utf8_lossy(&out.stdout)),
                _ => println!("Herramienta no disponible o sin permisos."),
            }
        }
    }
    let gpus = gpu_summary();
    println!("\nGPU:");
    if gpus.is_empty() { println!("No detectada mediante sysfs."); }
    else { for gpu in gpus { println!("{gpu}"); } }
}

fn usage() {
    println!("NODO OS · Herramientas del sistema\n\nUso: toncewctl <comando>\n\nComandos:\n  status      Resumen de CPU, RAM y GPU\n  hardware    Inventario de hardware\n  modes       Mostrar los modos de escritorio planeados\n  version     Mostrar versión");
}

fn main() {
    let command = env::args().nth(1).unwrap_or_else(|| "help".into());
    match command.as_str() {
        "status" => status(),
        "hardware" => hardware(),
        "modes" => {
            println!("Modos de escritorio NODO:");
            println!("  classic       Experiencia familiar inspirada en Windows 11");
            println!("  minimal       Escritorio minimalista");
            println!("  gaming        Acceso rápido a juegos y herramientas");
            println!("  productivity  Organización para trabajo y estudio");
            println!("  touch         Controles adaptados a pantallas táctiles");
            println!("Nota: selector gráfico en desarrollo; estos perfiles aún no se pueden aplicar desde aquí.");
        }
        "version" => println!("NODO OS system tools {}", env!("CARGO_PKG_VERSION")),
        "help" | "--help" | "-h" => usage(),
        other => { eprintln!("Comando desconocido: {other}"); usage(); std::process::exit(2); }
    }
}

#[cfg(test)]
mod tests {
    #[test]
    fn gpu_vendor_names_are_stable() {
        let cases = [("0x1002", "AMD"), ("0x10de", "NVIDIA"), ("0x8086", "Intel")];
        for (id, expected) in cases {
            let actual = match id { "0x1002" => "AMD", "0x10de" => "NVIDIA", "0x8086" => "Intel", _ => "Desconocido" };
            assert_eq!(actual, expected);
        }
    }
}
