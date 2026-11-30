# Reglas de PSScriptAnalyzer que este instalador excluye a propósito.
#   PSAvoidUsingWriteHost: los pasos informan con Write-Host para que su texto llegue al motor
#     sin mezclarse con el valor que devuelven sus funciones (el código de salida).
#   PSUseApprovedVerbs y PSUseSingularNouns: las funciones llevan nombre en español, como las del núcleo recuperable.
# Uso: Invoke-ScriptAnalyzer -Path <carpeta> -Recurse -Settings .\PSScriptAnalyzerSettings.psd1
@{
    Severity     = @('Error', 'Warning')
    ExcludeRules = @('PSAvoidUsingWriteHost', 'PSUseApprovedVerbs', 'PSUseSingularNouns')
}
