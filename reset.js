module.exports = {
  run: [
    {
      method: "shell.run",
      params: {
        message: [
          "node -e \"require('fs').rmSync('app/env',{recursive:true,force:true}); require('fs').rmSync('app/__pycache__',{recursive:true,force:true});\""
        ]
      }
    }
  ]
}
