using RefactoringExample;
using System;
using System.Collections.Generic;
using System.Globalization;
class Probe {
 public static void Main(){
  CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
  int i=0;
  foreach(int len in new int[]{1,100,101})
  foreach(int age in new int[]{17,18,24,25,60,65,66})
  foreach(int n in new int[]{0,5,6,10})
  foreach(bool vip in new bool[]{false,true}){
    Console.WriteLine($"CASE {++i} {len} {age} {n} {vip}");
    var d = new Dictionary<string, object>{{"age",age},{"name",new string('x',len)},{"orders",n},{"isVIP",vip}};
    Program.ProcessUser(d);
    Console.WriteLine($"CALC {Program.CalculateDiscount(vip,n)}");
  }
  foreach(int age in new int[]{17,18,24,25,60,65,66})
  foreach(double d in new double[]{0,0.10,0.15})
  foreach(bool a in new bool[]{false,true})
  foreach(string t in new string[]{"detailed","short"}){
    Console.WriteLine($"CASE {++i} {age} {d} {a} {t}");
    Program.GenerateReport("Check",age,d,a,new DateTime(2026,1,1,10,0,0),t);
  }
 }
}
