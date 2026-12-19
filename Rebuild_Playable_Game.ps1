$ErrorActionPreference = "Stop"

$dst = Join-Path $PSScriptRoot "Final project\The_Forgotten_Valley_Playable_Game\Windows\GAM537_ThirdPerson\Content\Paks\GAM537_ThirdPerson-Windows.ucas"

$expectedHash = "817A7309292C5EC244A0C3CDFA07613E2284192E76136B4B546D57E8E368DD46"

if (Test-Path -LiteralPath $dst) {
    $hash = (Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash
    if ($hash -eq $expectedHash) {
        Write-Host "Game file already exists and is valid."
        exit 0
    }
    throw "An existing game file has a different checksum."
}

$sizes = @(1073741824, 1073741824, 533619536)

foreach ($n in 1..3) {
    $part = "$dst.part$($n.ToString('000'))"
    if (!(Test-Path -LiteralPath $part)) {
        throw "Missing file: $part"
    }
    if ((Get-Item -LiteralPath $part).Length -ne $sizes[$n-1]) {
        throw "Incorrect file size: $part. Run git lfs pull."
    }
}

$temp = "$dst.rebuilding"
$out = [System.IO.File]::Open($temp, "CreateNew")

try {
    foreach ($n in 1..3) {
        $part = "$dst.part$($n.ToString('000'))"
        $inputFile = [System.IO.File]::OpenRead($part)
        try {
            $inputFile.CopyTo($out)
        }
        finally {
            $inputFile.Dispose()
        }
    }
}
finally {
    $out.Dispose()
}

$actualHash = (Get-FileHash -LiteralPath $temp -Algorithm SHA256).Hash

if ($actualHash -ne $expectedHash) {
    throw "Checksum verification failed."
}

Move-Item -LiteralPath $temp -Destination $dst
Write-Host "Game successfully reconstructed and verified."
