import sys;sys.path.insert(0,'tools')
exec(open('/tmp/cin/s/tijolo45.py').read().replace("11_amethyst_bricks","10_amethyst_bricks").split("ops=[")[0])
b=monta(np.concatenate([ramp,brilho]),rej_frio); salvar(b,'/mnt/project-files/cinabrio-familia/tijolos44-final.png'); print(medir(b))
