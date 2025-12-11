from core import utils

TZ = "347662413"

def main():
    active = True
    while active:
        ip = input("Enter IP address: ")
        mask = input("Enter mask: ")

        if utils.validate_ip(ip) and utils.validate_mask(mask):
            network, broadcast, host_count, cidr = utils.calculate_network(ip, mask)

            

            output_content = utils.arrange_content(ip, mask, network, broadcast, host_count, cidr)

            utils.save_to_file(ip, output_content, TZ)
            active = False

        else:
            print("Input is incorrect, try again \n")    

if __name__=="__main__":
    main()