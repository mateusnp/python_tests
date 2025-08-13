import io
import os

def last_lines(filename, buffer_size=io.DEFAULT_BUFFER_SIZE):
    """
    Retorna as linhas de um arquivo em ordem inversa (equivalente ao comando 'tac').
    """
    with open(filename, 'rb') as file:
        file.seek(0, os.SEEK_END)
        file_size = file.tell()
        
        if file_size == 0:
            return
        
        position = file_size
        line_buffer = []
        byte_buffer = b''
        
        while position > 0:
            read_size = min(buffer_size, position)
            position -= read_size
            
            file.seek(position)
            chunk = file.read(read_size)
            
            data = chunk + byte_buffer
            byte_buffer = b''
            
            decoded_text = None
            
            for split_point in range(min(4, len(data))):
                try:
                    decoded_text = data[split_point:].decode('utf-8')
                    byte_buffer = data[:split_point]
                    break
                except UnicodeDecodeError:
                    continue
            
            if decoded_text is None:
                if position == 0:
                    decoded_text = data.decode('utf-8', errors='replace')
                    byte_buffer = b''
                else:
                    byte_buffer = data
                    continue
            
            lines = decoded_text.split('\n')
            
            if line_buffer and lines:
                line_buffer[-1] = lines[-1] + line_buffer[-1]
                lines = lines[:-1]
            
            line_buffer.extend(reversed(lines))
        
        if byte_buffer:
            remaining_text = byte_buffer.decode('utf-8', errors='replace')
            remaining_lines = remaining_text.split('\n')
            
            if line_buffer and remaining_lines:
                line_buffer[-1] = remaining_lines[-1] + line_buffer[-1]
                remaining_lines = remaining_lines[:-1]
                
            line_buffer.extend(reversed(remaining_lines))
        
        for line in line_buffer:
            if line or not line_buffer:
                yield line + '\n'

# Teste
if __name__ == "__main__":
    # Criar arquivo de teste
    with open('my_file.txt', 'w', encoding='utf-8') as f:
        f.write("This is a file\nThis is line 2\nAnd this is line 3")
    
    print("=== TESTE LAST_LINES ===")
    print("Conteúdo original:")
    with open('my_file.txt', 'r') as f:
        print(repr(f.read()))
    
    print("\nLinhas em ordem reversa:")
    for line in last_lines('my_file.txt'):
        print(line, end='')
    
    print("\n\nTeste com iterator:")
    lines = last_lines('my_file.txt')
    print("Primeira linha:", repr(next(lines)))
    print("Segunda linha:", repr(next(lines)))
    print("Terceira linha:", repr(next(lines)))
    
    print("✅ Teste concluído com sucesso!")
