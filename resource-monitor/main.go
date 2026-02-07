package main

import (
	"fmt"
	"net/http"
	"time"

	"github.com/gin-gonic/gin"
	"github.com/shirou/gopsutil/v3/cpu"
	"github.com/shirou/gopsutil/v3/mem"
)

func main() {
	r := gin.Default()

	// CORs Middleware
	r.Use(func(c *gin.Context) {
		c.Writer.Header().Set("Access-Control-Allow-Origin", "*")
		c.Writer.Header().Set("Access-Control-Allow-Credentials", "true")
		c.Writer.Header().Set("Access-Control-Allow-Headers", "Content-Type, Content-Length, Accept-Encoding, X-CSRF-Token, Authorization, accept, origin, Cache-Control, X-Requested-With")
		c.Writer.Header().Set("Access-Control-Allow-Methods", "POST, OPTIONS, GET, PUT")

		if c.Request.Method == "OPTIONS" {
			c.AbortWithStatus(204)
			return
		}

		c.Next()
	})

	r.GET("/metrics", func(c *gin.Context) {
		// Get CPU usage
		// 0 means no interval, instant check. But for Percent, we usually need an interval.
		// However, gopsutil docs say if interval is 0, it compares to last call.
		// Let's use 0 for now as an instant snapshot might not be accurate but faster for an API.
		// Or better, let's use a small interval or just the last value if possible.
		// For simplicity in this demo, we verify with 0 (instant) or a small wait if needed.
		// Actually, cpu.Percent(0, false) returns the usage since last call or boot.
		cpuPercent, err := cpu.Percent(1*time.Second, false)
		if err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to get CPU usage"})
			return
		}

		// Get Memory usage
		v, err := mem.VirtualMemory()
		if err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to get Memory usage"})
			return
		}

		c.JSON(http.StatusOK, gin.H{
			"cpu_percent": cpuPercent[0],
			"ram_usage": gin.H{
				"total":        v.Total,
				"available":    v.Available,
				"used":         v.Used,
				"used_percent": v.UsedPercent,
			},
		})
	})

	fmt.Println("Server running on http://localhost:8080")
	r.Run(":8080")
}
