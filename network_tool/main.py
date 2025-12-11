from core import output_string, utils

TZ = "347662413"

def main():
    active = True
    while active:
        ip = input("Enter IP address: ")
        mask = input("Enter mask: ")

        if utils.validate_ip(ip) and utils.validate_mask(mask):
            network, broadcast, host_count, CIDR = utils.calculate_network(ip, mask)

            net_class = utils.identify_class(CIDR)

            output_content = utils.arrange_content(ip, mask, net_class, network, broadcast, host_count, CIDR)

            #utils.save_to_file(ip, output_content, TZ)
            print(output_content)
            active = False
            
        else:
            print("Input is incorrect, try again \n")    

if __name__=="__main__":
    main()