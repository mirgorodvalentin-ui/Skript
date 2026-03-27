import paramiko
def ssh_command(ip,port, user,passwd, cmd):
    client= paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddpolicy())
    client.connect(ip, port=port, username=user,password=passwd)

    _, stdout, stderr=client.exec_command(cmd)
    outputt= stdout.readlines()+stderr.readlines()
    if outputt:
        print('---outputt---')
        for line in outputt:
            print(line.strip())

if __name__ =='__main__':
    import getpass
    # user=getpass.getuser()
    user=input('username:')
    password= getpass.getpass()

    ip=input('enter server ip: ') or '192.168.1.203'
    port= int(input('enter port or <CR>: ') or 2222)
    cmd= input('enter command or <CR>: ') or 'id'
    ssh_command(ip, port, user, password, cmd)

