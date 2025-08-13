
import base64, json, configparser, csv, io, xml.etree.ElementTree as ET
import gzip, binascii

def to_json(s): return json.dumps({"payload":{"message": s}})
def from_json(js): return json.loads(js)["payload"]["message"]

def to_yaml(s): return f"payload:\n  message: {s}"
def from_yaml(y): return y.split("message: ",1)[1].strip()

def to_toml(s): return f"[payload]\nmessage = \"{s}\""
def from_toml(t): return t.split("message = ",1)[1].strip().strip('"')

def to_ini(s):
    cfg = configparser.ConfigParser()
    cfg["payload"] = {"message": s}
    buf = io.StringIO(); cfg.write(buf); return buf.getvalue()
def from_ini(ini):
    cfg = configparser.ConfigParser(); cfg.read_string(ini)
    return cfg["payload"]["message"]

def to_xml(s):
    root = ET.Element("payload"); m = ET.SubElement(root, "message"); m.text = s
    return ET.tostring(root, encoding="unicode")
def from_xml(x):
    root = ET.fromstring(x); return root.findtext("message")

def to_csv(s):
    buf = io.StringIO(); w = csv.writer(buf); w.writerow(["message"]); w.writerow([s])
    return buf.getvalue()
def from_csv(c):
    buf = io.StringIO(c); r = csv.DictReader(buf); next(r) # skip header consumed
    buf = io.StringIO(c); rows = list(csv.reader(buf)); return rows[1][0]

def to_b64(s): return base64.b64encode(s.encode()).decode()
def from_b64(b): return base64.b64decode(b.encode()).decode()

def to_gzip_hex(s):
    gz = gzip.compress(s.encode())
    return binascii.hexlify(gz).decode()
def from_gzip_hex(h):
    gz = binascii.unhexlify(h.encode())
    return gzip.decompress(gz).decode()

def rot13(s): 
    return s.translate(str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
        "NOPQRSTUVWXYZABCDEFGHIJKLMnopqrstuvwxyzabcdefghijklm"
    ))

def reverse(s): return s[::-1]
