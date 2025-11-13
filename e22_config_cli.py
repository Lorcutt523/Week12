from enum import nonmember

import serial
import sys
import time

def hexd(b:bytes)->str:
    return ' '.join(f"{x:02x}" for x in b)

def open_serial(port, baud=9600):
    ser = serial.Serial(port, baud, timeout=0.5)
    time.sleep(0.05)
    ser.reset_input_buffer()
    ser.reset_output_buffer()
    return ser

def parse_reg(reg0: int):
    uart_map = {
        0b000: 1200, 0b001: 2400, 0b010: 4800,
        0b011: 9600, 0b100: 19200, 0b101: 38400,
        0b110: 57600, 0b111: 115200
    }
    parity_map = {0b00: "8N1", 0b01:"801", 0b10:"8E1", 0B11:"8N1"}
    air_map = {
        0b000: 0.3, 0b001: 1.2, 0b010: 2.4, 0b011: 4.8,
        0b
    }

def dump_full_config(ser):
    print("Reading full configuration")
    reg0 = read_register(ser, 0x03)
    reg1 = read_register(ser, 0x04)
    channel = read_register(ser, 0x05)
    addh = read_register(ser, 0x00)
    addl = read_register(ser, 0x01)
    netid = read_register(ser, 0x02)

    print(hexd(reg0), hexd(reg1), hexd(channel), hexd(addh), hexd(addl))

    if not all( [reg0,reg1,channel, addh, addl, netid] ):
        print("[!] Could not read all registers.")
        return


    uart_baud, parity, air = parse_reg0(rego[3])
    subpkt_len, tx_power = parse_reg1[3])


def send_cmd(ser:serial, cmd:bytes, wait=0.1):
    ser.reset_input_buffer()
    ser.reset_output_buffer()
    ser.write(cmd)
    ser.flush()
    time.sleep(wait)
    resp = ser.read(64)
    return resp


def read_register(ser, addr: int, length: int=1):
    cmd = bytes( [0xC1, addr, length] )
    resp = send_cmd(ser, cmd)
    if resp.startswith(b'\xC1'):
        return resp
    elif resp == b'':
        print("[!] no response from module")
        return None
    else:
        print("[!] unexpected response from module"), hexd(resp)
        return None


def main():
    if len(sys.argv) < 2:
        print("Usage: python e22_config_cli.py <serial port>")
        sys.exit(1)
    port = sys.argv[1]
    ser = open_serial(port, 9600)
    #resp = read_register(ser, 0x05)
    #print(hexd(resp))
    dump_full_config(ser)

if __name__ == '__main__':
    main()