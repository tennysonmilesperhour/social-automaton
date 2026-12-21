// Geck Inspect motion series. Builds from an authorized photograph, titles and a scored WAV.
// swiftc -swift-version 5 -O scripts/Motion.swift -o motion-render
import AppKit
import Foundation

struct Plan: Decodable {
    let focus: [Double]
    let scenes: [[String]]
    let accent: String?
}
func url(_ s:String) -> URL { URL(fileURLWithPath:s) }
let args=CommandLine.arguments
let plan=try JSONDecoder().decode(Plan.self,from:Data(contentsOf:url(args[1])))
let image=NSImage(contentsOf:url(args[2]))!
let file=url(args[4])
func color(_ h:String) -> NSColor {
    let n=Int(h,radix:16)!
    return NSColor(srgbRed:Double(n>>16)/255,green:Double((n>>8)&255)/255,blue:Double(n&255)/255,alpha:1)
}
let navy=color("090C11"),sky=color(plan.accent ?? "A8D8FF"),mint=color("9FF0C8"),white=color("F6FAFD")
func box(_ x:Double,_ y:Double,_ w:Double,_ h:Double,_ c:NSColor,_ radius:Double=0) {
    c.setFill()
    NSBezierPath(roundedRect:NSRect(x:x,y:y,width:w,height:h),xRadius:radius,yRadius:radius).fill()
}
func txt(_ str:String,_ x:Double,_ y:Double,_ size:Double,_ maxW:Double,_ c:NSColor,_ kind:Int=0) {
    var s=size
    while s>12 {
        let font:NSFont
        if kind==1 { font=NSFont.monospacedSystemFont(ofSize:s,weight:.semibold) }
        else {font=NSFont(name:kind==2 ? "AvenirNext-DemiBold":"AvenirNext-Heavy",size:s)!}
        let style:[NSAttributedString.Key:Any]=[.font:font,.foregroundColor:c,.kern:kind==1 ? 1.2 : -s*0.038]
        let a=NSAttributedString(string:str,attributes:style)
        if a.size().width<=maxW {a.draw(at:NSPoint(x:x,y:y+(size-s)*0.55));return}
        s-=1
    }
}
func ease(_ t:Double)->Double {1-pow(1-min(1,max(0,t)),4)}
func photo(_ frame:NSRect,_ zoom:Double,_ fx:Double,_ fy:Double,_ corner:Double){
    NSGraphicsContext.saveGraphicsState()
    NSBezierPath(roundedRect:frame,xRadius:corner,yRadius:corner).addClip()
    let k=max(frame.width/image.size.width,frame.height/image.size.height)*zoom
    let w=image.size.width*k,h=image.size.height*k
    let x=min(frame.minX,max(frame.maxX-w,frame.midX-fx*w))
    let y=min(frame.minY,max(frame.maxY-h,frame.midY-fy*h))
    image.draw(in:NSRect(x:x,y:y,width:w,height:h),from:.zero,operation:.copy,fraction:1,respectFlipped:true,hints:[.interpolation:NSImageInterpolation.high.rawValue])
    NSGraphicsContext.restoreGraphicsState()
}
func paint(_ i:Int,_ ctx:CGContext){
    let t=Double(i)/30, n=i/90, u=t-Double(n)*3, intro=ease(u/0.42), end=ease((u-2.8)/0.2)
    let row=plan.scenes[n],fx=plan.focus[0],fy=plan.focus[1]
    box(0,0,1080,1920,navy)
    let full=n==0 || n==2
    let shift=full ? 0 : 45*(1-intro)
    let edge=full ? 0.0:72.0
    let top=full ? 0.0 : 620.0+shift
    let bottom=full ? 1660.0:1194.0+shift
    let frame=NSRect(x:edge,y:top,width:1080-2*edge,height:bottom-top)
    let z=[1.02,1.18,1.32,1.04][n]+(n==1 ? -0.05:0.045)*u+end*0.07
    photo(frame,z,fx+0.018*sin(t*1.6),fy,full ? 0:40)
    if full {
        let grad=NSGradient(colors:[navy,navy.withAlphaComponent(0.84),navy.withAlphaComponent(0)])!
        grad.draw(from:NSPoint(x:0,y:50),to:NSPoint(x:0,y:805),options:[.drawsBeforeStartingLocation])
        grad.draw(from:NSPoint(x:0,y:1530),to:NSPoint(x:0,y:1000),options:[.drawsBeforeStartingLocation])
    } else {
        let line=NSBezierPath(roundedRect:frame,xRadius:40,yRadius:40)
        sky.withAlphaComponent(0.38).setStroke();line.lineWidth=3;line.stroke()
    }
    let up=n==0 ? 0:76*(1-intro)
    for j in 0..<4 {
        let x=76+Double(j)*227
        box(x,264,211,6,white.withAlphaComponent(0.24),3)
        box(x,264,211*(j<n ? 1 : (j==n ? u/3:0)),6,mint,3)
    }
    txt("GECK INSPECT   /   "+row[0],76,303,29,875,mint,1)
    txt(row[1],69,344+up,110,908,white)
    txt(row[2],69,459+up,110,904,sky)
    let b=30*(1-intro)+8*sin(t*3)
    for j in 0..<4 {
        let left=j%2==0, high=j<2
        let x=left ? 123-b:957+b,y=high ? 683-b:1127+b
        box(x-(left ? 0:55),y,60,5,white,2)
        box(x,y-(high ? 0:55),5,60,white,2)
    }
    let p=ease((u-0.14)/0.32)
    let yy=1180+30*(1-p)
    box(77,yy,475*p,84,mint,16)
    if p>0.8 {txt(row[3],102,yy+13,44,424,navy,1)}
    let drift=33*(1-ease((u-0.16)/0.38))
    txt(row[4],75,1294+drift,54,873,white,2)
    txt(row[5],75,1361+drift,54,872,white,2)
    box(76,1484,58+90*ease(u/0.55),5,sky,2)
    txt("geckinspect.com",76,1510,41,797,n==3 ? mint:sky,1)
    if end>0 { box(0,0,1080*end,1920,mint.withAlphaComponent(0.13)) }
}
let colorspace=CGColorSpaceCreateDeviceRGB()
let frameBytes=1080*1920*4
let pixels=UnsafeMutableRawPointer.allocate(byteCount:frameBytes,alignment:64)
let stdout = FileHandle.standardOutput
for i in 0..<360 {
    if args[3]=="--preview" && i != 0 && i%90 != 45 {continue}
    try autoreleasepool {
        let cg=CGContext(data:pixels,width:1080,height:1920,bitsPerComponent:8,bytesPerRow:1080*4,space:colorspace,bitmapInfo:CGBitmapInfo.byteOrder32Little.rawValue|CGImageAlphaInfo.premultipliedFirst.rawValue)!
        cg.translateBy(x:0,y:1920);cg.scaleBy(x:1,y:-1)
        NSGraphicsContext.current=NSGraphicsContext(cgContext:cg,flipped:true)
        paint(i,cg)
        NSGraphicsContext.current=nil
        if i==0 || i%90==45 {
            let rep=NSBitmapImageRep(cgImage:cg.makeImage()!)
            let dest=file.deletingPathExtension().path+(i==0 ? "-cover.png" : "-shot-\(i/90).jpg")
            try rep.representation(using:i==0 ? .png:.jpeg,properties:[:])!.write(to:url(dest))
        }
        if args[3] != "--preview" {try stdout.write(contentsOf:Data(bytesNoCopy:pixels,count:frameBytes,deallocator:.none))}
    }
}
pixels.deallocate()
