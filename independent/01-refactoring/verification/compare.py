from pathlib import Path
import tempfile,subprocess,re,shutil,os,sys,hashlib
source=Path(__file__).resolve().parents[1]
env=dict(os.environ,DOTNET_CLI_TELEMETRY_OPTOUT='1',DOTNET_NOLOGO='1',DOTNET_SKIP_FIRST_TIME_EXPERIENCE='1',DOTNET_GENERATE_ASPNET_CERTIFICATE='false')
def compare():
 outputs=[]
 with tempfile.TemporaryDirectory() as work:
    env.update(DOTNET_CLI_HOME=work,NUGET_PACKAGES=str(Path(work)/'pkgs'))
    for sub in ['original','src']:
        p=Path(work)/sub
        shutil.copytree(source/sub/'RPKApp1',p,ignore=shutil.ignore_patterns('bin','obj'))
        proj=p/'RPKApp1.csproj'
        cfg=proj.read_text(encoding="utf-8-sig")
        assert 'net8.0' in cfg
        proj.write_text(cfg.replace('net8.0','net10.0').replace('</OutputType>','</OutputType><StartupObject>Probe</StartupObject>'))
        shutil.copyfile(source/'verification'/'Probe.cs',p/'Probe.cs')
        (p/'NuGet.Config').write_text('<configuration><packageSources><clear /></packageSources></configuration>')
        ret=subprocess.run(['dotnet','build','-v:q','--disable-build-servers','-p:DisableTransitiveFrameworkReferenceDownloads=true'],env=env,cwd=p,capture_output=True,text=True,timeout=80)
        if ret.returncode:raise RuntimeError(ret.stdout[-1000:]+ret.stderr[-200:])
        text=subprocess.check_output(['dotnet',str(p/'bin/Debug/net10.0/RPKApp1.dll')],env=env,cwd=p,text=True,timeout=20)
        norm=re.sub(r'\b\d{2}:\d{2}:\d{2}\b','TIME',text)
        cases=norm.split('CASE ')[1:]
        assert len(cases)==252
        outputs.append(cases)
        print(sub,'build OK; cases =',len(cases))
 diffs=[n for n,(a,b) in enumerate(zip(*outputs),1) if a!=b]
 assert not diffs,diffs
 print('PASS 252/252: 168 ProcessUser + CalculateDiscount, 84 GenerateReport')
 print('Output normalized only for HH:MM:SS; .NET 10 temporary builds. Delivered sources: net8.0')
if __name__=='__main__':compare()
