from core import output_string

def dec_to_bin(num):
    output = ""
    num = int(num)
    while num > 0:
        remainder = num % 2
        num //= 2
        output += str(remainder)
    return output[::-1]

def bin_to_dec(num):
    num = list(num)
    result = 0
    mult = 1
    while num:
        last = num[-1]
        result += int(last) * mult
        mult *= 2
        num.pop() 
    return result

def find_split(num):
    count = 0
    for digit in num:
        if digit == '0':
            break
        else:
            count += 1
    return count
            
def split_mask(num, first_zero):
    return [num[:first_zero], num[first_zero:]]

def convert_ip(ip):
    binary = ''
    ip = ip.split('.')
    for octate in ip:
        oct_bin = dec_to_bin(octate)
        binary += '0' * (8-len(oct_bin)) + oct_bin

    
    return binary

def validate_ip(ip):
    valid = True
    split = ip.split('.')
    if len(split) != 4:
        valid = False
    
    for octate in split:
        if int(octate) > 255 or int(octate) < 0:
            valid = False
    
    return valid


def validate_mask(mask):
    valid = validate_ip(mask)

    bin_mask = convert_ip(mask)

    split_index = find_split(bin_mask)

    split = split_mask(bin_mask, split_index)

    if '0' in split[0] or '1' in split[1]:
        valid = False
    
    return valid

def convert_bin_ip(bin_ip):
    first = str(bin_to_dec(bin_ip[:8]))
    second = str(bin_to_dec(bin_ip[8:16]))
    third = str(bin_to_dec(bin_ip[16:24]))
    fourth = str(bin_to_dec(bin_ip[24:]))
    return first + '.' + second  + '.'  + third  + '.' + fourth

def get_cidr(bin_mask):
    cidr = 0

    for digit in bin_mask:
        if digit != '0':
            cidr += 1
        else:
            break
    return cidr

def calculate_network(ip, mask):
    network = ''
    
    bin_ip = convert_ip(ip)
    bin_mask = convert_ip(mask)


    
    cidr = get_cidr(bin_mask)

    host_bits = 32 - cidr

    for digit_index in range(cidr):
        network += bin_ip[digit_index]

    network_side = network
    
    network += '0' * host_bits

    broadcast = network_side + ('1' * host_bits)

    

    host_count = bin_to_dec(broadcast) - bin_to_dec(network) - 1

    network = convert_bin_ip(network)
    broadcast = convert_bin_ip(broadcast)

    return network, broadcast, host_count, cidr

def identify_class(cidr):
    class_type = 'Classless'

    match(cidr):
        case 8:
            class_type = 'Class A'
        case 16:
            class_type = 'Class B'
        case 24:
            class_type = 'Class C'
    
    return class_type

def arrange_content(ip, mask, network, broadcast, host_count, cidr):
    content = ""

    content += output_string.format_input_ip(ip)

    content += output_string.format_subnet_mask(mask)

    content += output_string.format_classful_status(identify_class(cidr))

    content += output_string.format_network_address(network)

    content += output_string.format_broadcast_address(broadcast)

    content += output_string.format_num_hosts(host_count)

    content += output_string.format_cidr_mask(cidr)

    return content

def save_to_file(ip, output_content, TZ):
    with open(f'subnet_info_{ip}_{TZ}.txt', 'w') as file:
        file.write(output_content)


