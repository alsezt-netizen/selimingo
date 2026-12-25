using System;using System.Diagnostics;using System.IO;using System.Reflection;using System.Windows.Forms;using Microsoft.Win32;
[assembly:AssemblyTitle("SELİMİNGO")][assembly:AssemblyVersion("1.0.0.0")]
static class P{
  static string Find(string exe){foreach(var h in new[]{Registry.CurrentUser,Registry.LocalMachine})using(var k=h.OpenSubKey(@"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\"+exe)){var v=k==null?null:k.GetValue(null) as string;if(v!=null&&File.Exists(v.Trim('"')))return v.Trim('"');}return null;}
  [STAThread]static void Main(){try{
    var dir=Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),"AdimAdimIngilizce");Directory.CreateDirectory(dir);
    var f=Path.Combine(dir,"index.html");
    using(var s=Assembly.GetExecutingAssembly().GetManifestResourceStream("app"))using(var o=File.Create(f))s.CopyTo(o);
    var b=Find("msedge.exe")??Find("chrome.exe");
    if(b!=null)Process.Start(b,"--app=\""+new Uri(f).AbsoluteUri+"\" --window-size=1200,860");else Process.Start(f);
  }catch(Exception e){MessageBox.Show("Program açılamadı: "+e.Message,"SELİMİNGO");}}
}
