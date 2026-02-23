#!/usr/bin/env python3
import re
import sys
import os
import time
import argparse
from datetime import datetime
from pathlib import Path

class Colors:
    WHITE = '\033[1;97m'
    GRAY = '\033[37m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_ddos_panel(total=0, lives=0, elapsed=0, speed=0, filename=""):
    os.system('clear' if os.name != 'nt' else 'cls')
    print(f"{Colors.WHITE}")
    
    print("╔══════════════════════════════════════════════════════════════════════╗")
    print("║{0:^78}{1}".format("🔥 CC CHECKER PANEL v5.0 - NIROBE INFINITY 🔥", Colors.WHITE))
    print("╠══════════════════════════════════════════════════════════════════════╣")
    
    # Troll Face Mini
    print("║  ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄  ║")
    print("║ ▐███▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀██▌║")
    print("║ ██▀ ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ ▀██ ║")
    print("║██▀  ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄  ▀██║")
    print("║██▌ ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ ▐██║")
    print("║██▄▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▄██║")
    print("║ ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀  ║")
    
    print("╠══════════════════════════════════════════════════════════════════════╣")
    print(f"║{Colors.CYAN:^12} {Colors.GREEN:^10} {Colors.YELLOW:^10} {Colors.BLUE:^10} {Colors.MAGENTA:^10}{Colors.WHITE}")
    print("║  TOTAL 👁️    |  LIVES 😂  |   HIT% 📈  |   TIME ⏱️  |  SPEED ⚡   ║")
    print("╠══════════════════════════════════════════════════════════════════════╣")
    hit_rate = (lives/total*100) if total else 0
    print(f"║  {Colors.CYAN}{total:>8,} {Colors.GREEN}| {lives:>6,} {Colors.YELLOW}| {hit_rate:>6.2f}% {Colors.BLUE}| {elapsed:>6.1f}s {Colors.MAGENTA}| {speed:>6.0f}/s ║{Colors.WHITE}")
    print("╠══════════════════════════════════════════════════════════════════════╣")
    print(f"║  📁 ARQUIVO: {filename:<60} {Colors.END}║")
    print("╚══════════════════════════════════════════════════════════════════════╝")
    print()

def luhn_checksum(card_number):
    digits = [int(d) for d in re.sub(r'[^\d]', '', card_number)]
    odd_digits = digits[-1::-2]
    even_digits = digits[-2::-2]
    checksum = sum(odd_digits)
    for d in even_digits:
        checksum += sum(divmod(d * 2, 10))
    return checksum % 10 == 0

def detect_card_type(card_number):
    clean = re.sub(r'[^\d]', '', card_number)
    patterns = {
        'VISA🪪': r'^4[0-9]{12}(?:[0-9]{3})?$',
        'MCARD💳': r'^5[1-5][0-9]{14}$|^2[2-7][0-9]{14}$',
        'AMEX🆘': r'^3[47][0-9]{13}$',
        'DISCOVER⭐': r'^6(?:011|5[0-9]{2})[0-9]{12}$'
    }
    for ctype, pattern in patterns.items():
        if re.match(pattern, clean):
            return ctype
    return 'UNKNOWN❓'

def save_live(cc_info, output_file):
    """Salva live no arquivo especificado"""
    with open(output_file, 'a') as f:
        timestamp = datetime.now().strftime('%H:%M:%S')
        f.write(f"[{timestamp}] {cc_info['full']} | {cc_info['type']} | BIN:{cc_info['bin']}\n")

def check_cc(card):
    clean = re.sub(r'[^\d]', '', card)
    if len(clean) < 13 or len(clean) > 19: 
        return {'valid': False, 'type': 'LEN❌', 'bin': '', 'last4': '', 'full': clean}
    
    valid = luhn_checksum(clean)
    ctype = detect_card_type(clean)
    return {'valid': valid, 'type': ctype, 'bin': clean[:6], 'last4': clean[-4:], 'full': clean}

def main():
    parser = argparse.ArgumentParser(description='CC Checker Panel v5.0')
    parser.add_argument('input_file', nargs='?', help='Arquivo de CCs')
    parser.add_argument('-o', '--output', default='lives.txt', help='Arquivo de output (default: lives.txt)')
    parser.add_argument('--screen', action='store_true', help='Só mostrar lives na tela (NÃO salva)')
    parser.add_argument('--clear', action='store_true', help='Limpar lives antigas')
    args = parser.parse_args()
    
    if not args.input_file:
        print_ddos_panel()
        print(f"{Colors.YELLOW}USAGE:{Colors.END}")
        print(f"{Colors.WHITE}python3 cc_checker.py ccs.txt -o lives.txt --screen{Colors.END}")
        print(f"{Colors.WHITE}python3 cc_checker.py lista.txt --clear{Colors.END}")
        return
    
    filename = args.input_file
    if not os.path.exists(filename):
        print(f"{Colors.RED}❌ ARQUIVO NÃO ENCONTRADO: {filename}{Colors.END}")
        return
    
    # Config output
    output_file = args.output
    if args.screen:
        output_file = None
        print(f"{Colors.YELLOW}👁️ MODO TELA - Lives só na tela (não salva){Colors.END}\n")
    
    # Limpa se pedido
    if args.clear and os.path.exists(output_file):
        os.remove(output_file)
        print(f"{Colors.GREEN}🧹 Lives antigas limpas!{Colors.END}\n")
    
    total = lives = 0
    start_time = time.time()
    last_update = 0
    
    print_ddos_panel(total, lives, 0, 0, os.path.basename(filename))
    
    with open(filename, 'r', encoding='utf-8', errors='ignore') as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line: continue
            
            total += 1
            result = check_cc(line)
            
            if result['valid']:
                lives += 1
                
                # Mostra na tela SEMPRE
                print(f"{Colors.GREEN}😂 LIVE! {Colors.WHITE}| {result['full']} | {result['type']} | BIN:{result['bin']} | ****{result['last4']}{Colors.END}")
                
                # Salva se não for modo screen
                if not args.screen and output_file:
                    save_live(result, output_file)
            
            # Update painel
            now = time.time()
            if now - last_update > 0.3 or total < 5:
                elapsed = now - start_time
                speed = total / max(elapsed, 1)
                print_ddos_panel(total, lives, elapsed, speed, os.path.basename(filename))
                last_update = now
    
    # Final
    elapsed = time.time() - start_time
    speed = total / max(elapsed, 1)
    hit_rate = (lives/total*100) if total else 0
    
    print_ddos_panel(total, lives, elapsed, speed, os.path.basename(filename))
    print(f"{Colors.BOLD}{Colors.WHITE}{'═' * 80}{Colors.END}")
    print(f"{Colors.GREEN}🎉 FINALIZADO!{Colors.END}")
    print(f"{Colors.CYAN}📊 Total: {total:,} | Lives: {lives} | Hit: {hit_rate:.2f}% | Tempo: {elapsed:.1f}s{Colors.END}")
    
    if output_file and not args.screen:
        print(f"{Colors.MAGENTA}💾 LIVES SALVAS → {output_file}{Colors.END}")
        print(f"{Colors.YELLOW}📁 Pasta: {os.path.abspath(output_file)}{Colors.END}")
    elif args.screen:
        print(f"{Colors.YELLOW}👁️ Lives mostradas na tela (não salvas){Colors.END}")

if __name__ == "__main__":
    main()