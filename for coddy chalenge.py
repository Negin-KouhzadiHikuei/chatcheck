class GardenPestRemoval {
    public static int gardenPestRemoval(int[][] garden, int threshold) {
        // Write code here
        int rows = garden.length;
        int cols = garden[0].length;
        int totalpestcount = 0;

        for (int i = 0; i < cols; i++){
            for(int j = 0; j < cols; j++){
                int surroundingpestcount = 0;

                //check the surrounding cells
                if (i > 0){
                    surroundingpestcount += garden[i - 1][j]; //up
                }
                if (i < rows -1){
                    surroundingpestcount += garden[i + 1][j]; //down
                }
                if (j > 0){
                    surroundingpestcount += garden[i][j - 1]; //left
                }
                if (j < cols - 1){
                    surroundingpestcount += garden [i][j + 1]; //right
                }
                // check if the surranding pest count is less than or equal to the threshold
                if (surroundingpestcount <= threshoold){
                    totalpestcount += garden[i][j];
                }

            }
        } 
        // reverse the digits of the total pest count
        int reversedcount = 0;
        while (totalpestcount > 0){
            reversedcount = reversedcount * 10 + totalpestcount % 10;
            totalpestcount /= 10;
        }
        return reversedcount;
    }
}

