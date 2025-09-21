import serial as pyserial
import serial.tools.list_ports

class SerialReader:
    def __init__(self):
        self.ser = None
        self.baud = 9600

    def open_port(self, port):
        """Apre la porta seriale. Ritorna True se riuscito, False altrimenti."""
        try:
            if self.ser and self.ser.is_open:
                self.ser.close()
            self.ser = pyserial.Serial(port, self.baud, timeout=2)
            # Pulisce il buffer iniziale
            self.ser.reset_input_buffer()
            print(f"Porta {port} aperta correttamente.")
            return True
        except Exception as e:
            print(f"Errore apertura porta {port}: {e}")
            self.ser = None
            return False

    def close_port(self):
        """Chiude la porta se aperta."""
        if self.ser and self.ser.is_open:
            self.ser.close()
            self.ser = None

    def read_dht_serial(self):
        """Legge una riga da Arduino e ritorna temperatura e umidità."""
        if not self.ser or not self.ser.is_open:
            return None, None
        try:
            line = self.ser.readline().decode('utf-8').strip()
            if line == "" or line.upper() == "ERROR":
                return None, None
            t_str, h_str = line.split(",")
            return float(t_str), float(h_str)
        except Exception:
            return None, None

    @staticmethod
    def list_ports():
        """Restituisce tutte le porte seriali disponibili."""
        return [p.device for p in pyserial.tools.list_ports.comports()]
